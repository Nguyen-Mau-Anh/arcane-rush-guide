"""Check that every [[type:Name]] link in the published guides resolves to real game data.

Resolution matches the website (src/lib/data.ts resolveRef): an explicit id wins ([[relic:Mithril Mead#Relic_SK_10_1]]);
otherwise units/heroes/relics/spells/items resolve by exact name to the FIRST record, keywords case-insensitively,
dealers by route.

Errors (exit code 1):
  - unresolved name, or an #id that does not exist / names a different card
  - ambiguous name without an #id: the name belongs to more than one distinct card (two relics called "Drakeheart",
    two heroes called "Astrid", ...), so the hover card may show the wrong one. Versions of one unit family
    (same name, same family) are not ambiguous.

Usage: python3 -I tools/check_refs.py [files...]   (default: src/content/guides/*.md and src/content/dealers/*.md)
"""
import difflib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "src" / "data"
REF_RE = re.compile(r"\[\[(?:(unit|hero|relic|spell|kw|dealer|item):)?([^\]|#]+?)(?:#([A-Za-z0-9_.-]+))?(?:\|[^\]]+)?\]\]")


def load(name: str, key: str) -> list:
    d = json.loads((DATA / f"{name}.json").read_text())
    return d.get(key, []) if isinstance(d, dict) else d


records = {
    "unit": load("units", "units"),
    "hero": load("heroes", "heroes"),
    "relic": load("relics", "relics"),
    "spell": load("spells", "spells"),
    "item": load("items", "items"),
}
by_id = {t: {r["id"]: r for r in rs} for t, rs in records.items()}
cands = {t: defaultdict(list) for t in records}
for t, rs in records.items():
    for r in rs:
        cands[t][r["name"]].append(r)


def distinct(t, rs):
    """Records that are genuinely different cards (unit versions of one family count once)."""
    if t == "unit":
        return list({(r.get("family") or r["id"]): r for r in rs}.values())
    return rs


names = {t: set(c) for t, c in cands.items()}
names["dealer"] = {d["route"] for d in load("dealers", "dealers")}
names["kw"] = {k["name"].lower() for k in load("keywords", "keywords")}

files = [Path(a) for a in sys.argv[1:]] or sorted((ROOT / "src" / "content" / "guides").glob("*.md")) + sorted(
    (ROOT / "src" / "content" / "dealers").glob("*.md"))
total = bad = 0
for f in files:
    for n, line in enumerate(f.read_text().splitlines(), 1):
        for m in REF_RE.finditer(line):
            t, name, rid = m.group(1) or "unit", m.group(2).strip(), m.group(3)
            total += 1
            where = f"{f.relative_to(ROOT) if f.is_absolute() else f}:{n}"
            if rid:
                rec = by_id.get(t, {}).get(rid)
                if not rec:
                    bad += 1
                    print(f"{where}: [[{t}:{name}#{rid}]] — no {t} with id {rid}")
                elif rec["name"] != name:
                    bad += 1
                    print(f"{where}: [[{t}:{name}#{rid}]] — id {rid} is {rec['name']!r}, not {name!r}")
                continue
            key = name.lower() if t == "kw" else name
            if key in names[t]:
                if t in cands:
                    d = distinct(t, cands[t][name])
                    if len(d) > 1:
                        bad += 1
                        opts = ", ".join(f"{r['id']} ({r.get('dealer') or r.get('kind') or '-'})" for r in d)
                        print(f"{where}: ambiguous [[{t}:{name}]] — {len(d)} cards share this name: {opts}. "
                              f"Pin one with [[{t}:{name}#<id>]]")
                continue
            bad += 1
            pool = names[t]
            sugg = difflib.get_close_matches(key, pool, n=1, cutoff=0.6)
            other = [ot for ot, ns in names.items() if ot != t and (name.lower() if ot == "kw" else name) in ns]
            hint = f" — did you mean [[{t}:{sugg[0]}]]?" if sugg else ""
            if other:
                hint += f" (exists as type {other[0]})"
            print(f"{where}: unresolved [[{t}:{name}]]{hint}")
print(f"{total} links checked, {bad} problem(s).")
sys.exit(1 if bad else 0)
