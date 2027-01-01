"""Download every image the official Arcane Rush wiki references, convert to WebP, save into the project.

Usage: python3 -I download_images.py <wiki_raw_dir> <wiki.js> <out_public_img_dir> [--recheck]
Existing files are skipped. --recheck downloads them again and replaces those whose art changed: card art carries the
official card text, so a changed image often means a balance change. Changed keys are printed as "changed: <key>".
Writes <out>/_manifest.json mapping original wiki path -> local webp path (only successes).
"""
import concurrent.futures as cf
import glob
import io
import json
import multiprocessing as mp
import os
import re
import sys
import time
import urllib.request

from PIL import Image, ImageChops

RAW, BUNDLE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
RECHECK = "--recheck" in sys.argv[4:]
BASE = "https://wiki.arcanerush.geargames.com"
UA = {"User-Agent": "Mozilla/5.0 (fan-guide image cache)"}


def L(name):
    return json.load(open(glob.glob(os.path.join(RAW, f"*_{name}.json"))[0]))


He, JK, T4, QK, Or, Ml, BS = (L(n) for n in ["He", "JK", "T4", "QK", "Or", "Ml", "BS"])
bundle = open(BUNDLE, encoding="utf-8").read()

# Each job: (key, [candidate wiki paths], max_width)
jobs = {}


def add(key, cands, w=320):
    if key not in jobs:
        jobs[key] = (cands, w)


for c in He:  # units (normal + golden)
    add(f"cards/{c['id']}", [f"/assets/img/cards/{c['id']}.png"])
    add(f"cards/{c['id']}_Gold", [f"/assets/img/cards/{c['id']}_Gold.png"])
for t in T4:  # spells, treasures, tokens, summons — wiki tries cards/, spells/, treasures/
    if t["id"].startswith("SK_"):
        continue  # unit cards: already fetched under cards/
    for sfx in ("", "_Gold"):
        i = t["id"] + sfx
        add(f"items/{i}", [f"/assets/img/cards/{i}.png", f"/assets/img/spells/{i}.png",
                           f"/assets/img/treasures/{i}.png", f"/assets/img/modules/{i}.png"])
for h in JK:
    add(f"heroes/{h['id']}", [h["image"]])
for q in QK:
    p = q.get("image_name")
    if p:
        add(p.replace("/assets/img/", "").rsplit(".", 1)[0], [p], 256)
for k in Or:
    p = k.get("image_name")
    if p:
        add(p.replace("/assets/img/", "").rsplit(".", 1)[0], [p], 256)
for d in Ml:
    add(f"home/dealer/{d['imageName'].rsplit('.', 1)[0]}", [f"/assets/img/home/dealer/{d['imageName']}"], 512)
    for r in d["races"]:
        add(f"icons/Race_{r}", [f"/assets/img/icons/Race_{r}.png"], 128)
for p in BS:
    add(f"gacha/{p['iconName'].rsplit('.', 1)[0]}", [f"/assets/img/gacha/{p['iconName']}"], 512)
# Treasure keyword art the wiki lists by bare file name (no T4 entry), e.g. Treasure_Chest_Gain_Gold.png (Pieces of
# Eight: "gain gold") and Treasure_Chest_Make_Card_Gold.png (Gilded Compass). Served from /assets/img/treasures/.
for k in Or:
    for grp in k.get("treasure") or []:
        for f in grp.get("image", []):
            if isinstance(f, str) and "/" not in f:
                add(f"treasures/{f.rsplit('.', 1)[0]}", [f"/assets/img/treasures/{f}"])
# every other literal image path in the bundle (guides, icons, banners, keyword art, ...)
for p in sorted(set(re.findall(r"/assets/img/[A-Za-z0-9_./ -]+\.(?:png|jpg|jpeg|webp|gif)", bundle))):
    add(p.replace("/assets/img/", "").rsplit(".", 1)[0], [p], 640)

os.makedirs(OUT, exist_ok=True)


def fetch(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url.replace(" ", "%20"), headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                ctype = r.headers.get("Content-Type", "")
                data = r.read()
            if not ctype.startswith("image/"):
                return None  # SPA fallback html => missing
            return data
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return "ERR"


def same_picture(a, b):
    """Compare pixels, not bytes: another Pillow/libwebp version encodes the same picture differently.

    Scored on 8x8 block averages (0-255). Re-encodes score 0; real card text or art changes scored 56 and up.
    """
    def flat(data):
        im = Image.open(io.BytesIO(data)).convert("RGBA")
        return Image.alpha_composite(Image.new("RGBA", im.size, (128, 128, 128, 255)), im).convert("RGB")

    x, y = flat(a), flat(b)
    if x.size != y.size:
        return False
    return max(hi for _, hi in ImageChops.difference(x, y).reduce(8).getextrema()) < 10


def run(item):
    key, (cands, w) = item
    dest = os.path.join(OUT, key + ".webp")
    exists = os.path.exists(dest)
    if exists and not RECHECK:
        return key, os.path.relpath(dest, OUT), "cached"
    errored = False
    for path in cands:
        data = fetch(BASE + path)
        if data == "ERR":
            errored = True
            continue
        if data is None:
            continue
        try:
            im = Image.open(io.BytesIO(data))
            im.load()
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGBA")
            im.thumbnail((w, w * 4))
            buf = io.BytesIO()
            im.save(buf, "WEBP", quality=78, method=5)
            if exists:
                with open(dest, "rb") as f:
                    if same_picture(f.read(), buf.getvalue()):
                        return key, os.path.relpath(dest, OUT), "cached"
                print(f"changed: {key}", flush=True)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "wb") as f:
                f.write(buf.getvalue())
            return key, os.path.relpath(dest, OUT), path
        except Exception:
            errored = True
    if exists:  # never drop a good local copy because the wiki is unavailable
        return key, os.path.relpath(dest, OUT), "cached"
    return key, None, "error" if errored else "missing"


items = list(jobs.items())
print(f"{len(items)} image jobs", flush=True)
manifest, missing, errors = {}, [], []
# processes, not threads: decoding and encoding is the slow part, and threads would share one Python lock.
# fork, because this file has no __main__ guard for spawned workers to import safely.
with cf.ProcessPoolExecutor(max_workers=min(10, os.cpu_count() or 1), mp_context=mp.get_context("fork")) as ex:
    for n, (key, rel, how) in enumerate(ex.map(run, items), 1):
        if rel:
            manifest[key] = rel
        elif how == "missing":
            missing.append(key)
        else:
            errors.append(key)
        if n % 200 == 0:
            print(f"{n}/{len(items)} ok={len(manifest)} missing={len(missing)} err={len(errors)}", flush=True)

json.dump({"images": manifest, "missing": missing, "errors": errors},
          open(os.path.join(OUT, "_manifest.json"), "w"), indent=0)
print(f"DONE ok={len(manifest)} missing={len(missing)} err={len(errors)}", flush=True)
