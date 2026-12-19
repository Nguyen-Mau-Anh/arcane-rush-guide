"""Re-download the raw sources into tools/.cache/ (run at the start of each new season).

1. Official wiki (wiki.arcanerush.geargames.com): fetch index.html, find the hashed JS bundle, save it,
   then statically extract its pure-literal data blocks into tools/.cache/wiki_raw/ (no code is executed).
2. Community planner (arcanerushed.app): fetch index.html, find data.<hash>.js, decode its gzipped
   base64 payload into tools/.cache/planner_data.json.

Usage: python3 -I tools/fetch_sources.py   (then: npm run data && npm run images)
"""
import base64
import gzip
import json
import re
import shutil
import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "tools" / ".cache"
UA = {"User-Agent": "Mozilla/5.0 (arcane-rush-guide data refresh)"}


def get(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


CACHE.mkdir(parents=True, exist_ok=True)

# 1. official wiki bundle. Everything is staged and validated first, so a broken wiki deploy never destroys the last
#    good copy. (The host answers 200 + index.html for missing files, so the status code alone proves nothing.)
def fetch_wiki() -> None:
    wiki = "https://wiki.arcanerush.geargames.com"
    js = re.search(r'src="(/assets/index-[^"]+\.js)"', get(wiki + "/").decode())
    if not js:
        raise RuntimeError("could not find the JS bundle in index.html (layout changed)")
    bundle = get(wiki + js.group(1))
    if bundle.lstrip()[:1] == b"<":
        raise RuntimeError(f"{js.group(1)} is served as an HTML page, not JavaScript (broken wiki deploy, try again later)")
    new_js, new_raw = CACHE / "wiki_bundle.new.js", CACHE / "wiki_raw.new"
    new_js.write_bytes(bundle)
    shutil.rmtree(new_raw, ignore_errors=True)
    new_raw.mkdir()
    subprocess.run(["node", str(ROOT / "tools" / "extract_wiki.mjs"), str(new_js), str(new_raw)], check=True, cwd=ROOT)
    shutil.rmtree(CACHE / "wiki_raw", ignore_errors=True)
    new_raw.rename(CACHE / "wiki_raw")
    new_js.replace(CACHE / "wiki_bundle.js")
    print("wiki bundle:", js.group(1))


wiki_error = None
try:
    fetch_wiki()
except (RuntimeError, OSError, subprocess.CalledProcessError) as e:
    wiki_error = e

# 2. community planner data
planner = "https://arcanerushed.app"
html = get(planner + "/").decode()
m = re.search(r'src="(/assets/data\.[^"]+\.js)"', html)
if not m:
    raise SystemExit("Could not find the planner data bundle — arcanerushed.app layout changed.")
blob = re.search(r"window\.__ARD='([^']+)'", get(planner + m.group(1)).decode())
if not blob:
    raise SystemExit("Planner data payload format changed.")
data = json.loads(gzip.decompress(base64.b64decode(blob.group(1))))
(CACHE / "planner_data.json").write_text(json.dumps(data, ensure_ascii=False))
print("planner data:", m.group(1), "keys:", ", ".join(data))
if wiki_error:
    raise SystemExit(f"PARTIAL REFRESH: planner updated, but the official wiki was NOT: {wiki_error}. "
                     "The previous wiki copy in tools/.cache/ was kept.")
print("Sources refreshed. Next: npm run data && npm run images")
