"""Build labelled contact sheets of card TEXT regions for cards whose effect text isn't in any data source.

Spells (and some old unit versions) only carry their text inside the card art on the official wiki, so the
text has to be read off the images. This downloads the full-resolution PNGs, crops the name+text area,
and tiles 8 crops per sheet with the card key printed above each crop.

Usage: python3 -I tools/make_transcription_sheets.py <work_dir>
Writes <work_dir>/orig/*.png, <work_dir>/sheets/sheet_NNN.png and <work_dir>/sheets/index.json
({sheet: [{key, id, entity, variant, label}]}).
"""
import concurrent.futures as cf
import json
import sys
import time
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "src" / "data"
BASE = "https://wiki.arcanerush.geargames.com/assets/img"
UA = {"User-Agent": "Mozilla/5.0 (arcane-rush-guide transcription)"}
WORK = Path(sys.argv[1])
(WORK / "orig").mkdir(parents=True, exist_ok=True)
(WORK / "sheets").mkdir(parents=True, exist_ok=True)


def load(name, key):
    d = json.loads((DATA / f"{name}.json").read_text())
    return d.get(key, []) if isinstance(d, dict) else d


jobs = []  # (label, entity, id, variant, [candidate paths])
for s in load("spells", "spells"):
    if s.get("text"):
        continue
    img = (s.get("image") or "").replace("/img/", "").removesuffix(".webp")
    stem = img.split("/", 1)[1] if "/" in img else f"Card_{s['id']}"
    cands = [f"spells/{stem}.png", f"cards/{stem}.png", f"treasures/{stem}.png", f"modules/{stem}.png"]
    jobs.append((f"spell:{s['id']}", "spell", s["id"], "normal", cands))
for u in load("units", "units"):
    if u.get("effect"):
        continue
    jobs.append((f"unit:{u['id']}", "unit", u["id"], "normal", [f"cards/{u['id']}.png"]))
    jobs.append((f"unit:{u['id']}_Gold", "unit", u["id"], "golden", [f"cards/{u['id']}_Gold.png"]))


def fetch(job):
    label, entity, id_, variant, cands = job
    dest = WORK / "orig" / (label.replace(":", "__") + ".png")
    if dest.exists():
        return job, dest
    for c in cands:
        for attempt in range(3):
            try:
                with urllib.request.urlopen(urllib.request.Request(f"{BASE}/{c}", headers=UA), timeout=40) as r:
                    if not r.headers.get("Content-Type", "").startswith("image/"):
                        break
                    dest.write_bytes(r.read())
                    return job, dest
            except Exception:
                time.sleep(1 + attempt)
    return job, None


got, missing = [], []
with cf.ThreadPoolExecutor(8) as ex:
    for job, dest in ex.map(fetch, jobs):
        (got if dest else missing).append((job, dest))
print(f"{len(got)} images, {len(missing)} without any image: {[j[0] for j, _ in missing][:10]}")

try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
except OSError:
    font = ImageFont.load_default()

CROP_W, LABEL_H, COLS, PER = 600, 32, 2, 8
index = {}
for n in range(0, len(got), PER):
    batch = got[n:n + PER]
    crops = []
    for job, dest in batch:
        im = Image.open(dest).convert("RGBA")
        w, h = im.size
        c = im.crop((0, int(h * 0.56), w, int(h * 0.97)))
        c = c.resize((CROP_W, int(c.height * CROP_W / c.width)))
        crops.append((job, c))
    cell_h = max(c.height for _, c in crops) + LABEL_H
    rows = (len(crops) + COLS - 1) // COLS
    sheet = Image.new("RGB", (CROP_W * COLS, cell_h * rows), "white")
    d = ImageDraw.Draw(sheet)
    entries = []
    for i, (job, c) in enumerate(crops):
        x, y = (i % COLS) * CROP_W, (i // COLS) * cell_h
        tag = f"#{i + 1} {job[0]}"
        d.rectangle([x, y, x + CROP_W - 1, y + LABEL_H - 1], fill="#ffe680")
        d.text((x + 8, y + 4), tag, fill="black", font=font)
        sheet.paste(c, (x, y + LABEL_H), c)
        entries.append({"slot": i + 1, "key": job[0], "entity": job[1], "id": job[2], "variant": job[3], "image": str(dest)})
    name = f"sheet_{n // PER + 1:03d}.png"
    sheet.save(WORK / "sheets" / name)
    index[name] = entries
(WORK / "sheets" / "index.json").write_text(json.dumps(index, indent=1))
print(f"{len(index)} sheets in {WORK / 'sheets'}")
