"""Check src/data/my_builds.json: every card and relic id exists, and boards never use one unit slot twice.

Usage: python3 -I tools/check_builds.py     exit 1 on any error
"""
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "src" / "data"


def load(name):
    d = json.loads((DATA / f"{name}.json").read_text())
    return d.get(name, []) if isinstance(d, dict) else d


units = {u["id"]: u for u in load("units")}
relics = {r["id"] for r in load("relics")}
builds = json.loads((DATA / "my_builds.json").read_text())["builds"]
neutral = {i for b in builds if b["dealer"] == "jingle_jack" for i in b["equipped"]}
errors = []
for b in builds:
    who, equipped = b["dealer"], set(b["equipped"])
    for i in equipped:
        if i not in units or not units[i].get("inPool"):
            errors.append(f"{who}: {i} is not a shop card any more")
    # cards you can't equip, only make during a run (Paragons, Spiders, spells); "extras" explains them
    created = {x["id"] for x in b.get("extras", {}).get("cards", [])}
    errors += [f"{who}: unknown card {i}" for i in created if i not in units]
    buys = [(t["tier"], x["id"]) for t in b["tiers"] for x in t["buys"]]
    for tier, i in buys:
        if i in units and units[i]["tier"] != tier:
            errors.append(f"{who}: {units[i]['name']} is listed at tier {tier} but is tier {units[i]['tier']}")
    board = [i for i in b["board"] if i]
    for i in board + [i for _, i in buys]:
        if i not in equipped | neutral | created:
            errors.append(f"{who}: {i} is used but not equipped")
    families = [units[i]["family"] for i in board if i in units and i not in created]
    if len(families) != len(set(families)):
        errors.append(f"{who}: two board cards share a unit slot")
    errors += [f"{who}: unknown relic {r['id']}" for r in b["relics"] if r["id"] not in relics]
print("\n".join(errors + [f"{len(builds)} build(s) checked, {len(errors)} problem(s)."]))
sys.exit(bool(errors))
