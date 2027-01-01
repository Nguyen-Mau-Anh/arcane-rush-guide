"""Final pass over src/data: fill text that no data source has, and record where every effect text came from.

Runs last in tools/build_data.py (after units/heroes/relics_spells/core). Idempotent.

1. Card-art transcriptions (tools/transcriptions/card_text.json, read off the official wiki's card images) fill
   EMPTY text only, never overwriting source data, and mark the record "card-art transcription":
     units.json  effect / goldenEffect      (keys unit:<id>, unit:<id>_Gold)
     spells.json text / goldenText          (keys spell:<id> or unit:<id>, and their _Gold)
     items.json  text / goldenText          (same keys; items duplicate modules, MegaMods, Paragons, Guardians,
                                              Traps, Treasures and keyword spells that also live in units/spells)
2. items.json gets the text its twin record already has in units.json or spells.json, with that record's source.
3. Card images: a unit whose image path is missing on disk falls back to items/<id>.webp when that exists
   (Modules and Treasures were saved under items/).
4. Provenance: every unit gets effectAsOf / statsAsOf, and units of the factions named in the 30 Nov 2026 balance
   update get a "recheck" flag, because their effect text was captured before it.
5. Overrides (card_text.json "overrides") correct source text that newer official card art contradicts. Each applies
   only while the source still has the old "from" text, so it switches itself off once the source catches up.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "src" / "data"
IMG = ROOT / "public" / "img"
CACHE = ROOT / "tools" / ".cache"
CARD_TEXT = json.loads((ROOT / "tools" / "transcriptions" / "card_text.json").read_text())
T = CARD_TEXT["entries"]
TX = "card-art transcription"

PLANNER = json.loads((CACHE / "planner_data.json").read_text(encoding="utf-8")) if (CACHE / "planner_data.json").exists() else {}
BOOK = PLANNER.get("book") or {}
WIKI_PATCH = "2.8.2"  # wiki bundle constant patchVersion (see src/content/research/modes-systems.md)

# Official @ArcaneRushh post (30 Nov 2026), seen via a search snippet: balance changes to these factions.
# The individual changes were not collected, so every unit of these races may differ from our text.
BALANCE_2026_11_30 = {"Arcanist", "Demon", "Ninja", "Aztec", "Dragon", "Undead"}


def load(name):
    p = DATA / f"{name}.json"
    d = json.loads(p.read_text())
    return p, d, (d[name] if isinstance(d, dict) else d)


def save(p, d):
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")


def tx(*keys):
    for k in keys:
        t = T.get(k)
        if t and t.get("text"):
            return t["text"]
    return None


# Cards whose art file name differs from the card id (the wiki serves them from treasures/<file>).
IMAGE_ALIAS = {"Treasure_Chest_Gain": "treasures/Treasure_Chest_Gain_Gold"}
# Treasures that exist only in the official Treasure keyword's art list (no card record, no name entry).
EXTRA_ITEMS = [("Treasure_Chest_Make_Card_Gold", "treasure", "treasures/Treasure_Chest_Make_Card_Gold")]


def alias_image(i, gold=False):
    a = IMAGE_ALIAS.get(i)
    if a:
        k = a + ("_Gold" if gold else "")
        if (IMG / f"{k}.webp").exists():
            return f"/img/{k}.webp"
    return None


# ---------------------------------------------------------------- overrides
for name in ("units", "heroes"):
    p, d, rows = load(name)
    by_id = {r["id"]: r for r in rows}
    for o in (o for o in CARD_TEXT.get("overrides", []) if o["file"] == name):
        r = by_id.get(o["id"])
        if r and r.get(o["field"]) == o["from"]:
            r[o["field"]] = o["to"]
            if name == "units":
                r["effectSource"] = TX
        elif not r or r.get(o["field"]) != o["to"]:
            print(f"override no longer needed, source changed: {o['id']} {o['field']} (remove it from card_text.json)")
    save(p, d)

# ---------------------------------------------------------------- units
up, ud, units = load("units")
n_units = n_img = 0
for u in units:
    i = u["id"]
    t, g = tx(f"unit:{i}"), tx(f"unit:{i}_Gold")
    if t and not u.get("effect"):
        u["effect"], u["effectSource"] = t, TX
        n_units += 1
    if g and not u.get("goldenEffect"):
        u["goldenEffect"] = g
        if not u.get("effectSource"):
            u["effectSource"] = TX
    for key, gold in (("image", False), ("goldenImage", True)):
        a = alias_image(i, gold)
        if a and not (ROOT / "public" / (u.get(key) or "x").lstrip("/")).exists():
            u[key] = a
            n_img += 1
    for key, alt in (("image", f"items/{i}"), ("goldenImage", f"items/{i}_Gold")):
        cur = u.get(key)
        if (not cur or not (ROOT / "public" / cur.lstrip("/")).exists()) and (IMG / f"{alt}.webp").exists():
            u[key] = f"/img/{alt}.webp"
            n_img += 1
    src = u.get("effectSource")
    if src == "bookmap":
        u["effectAsOf"] = {"source": BOOK.get("source", "community planner bookmap"),
                           "appVersion": BOOK.get("appVersion"), "syncedAt": BOOK.get("syncedAt")}
        if (u.get("releasedAt") or "") > (BOOK.get("syncedAt") or "9999"):
            # the planner added this card after the sync date it reports, so that date would be wrong here
            u["effectAsOf"] = {"source": u["effectAsOf"]["source"]}
    elif src == TX:
        u["effectAsOf"] = {"source": "official wiki card art", "patch": WIKI_PATCH}
    elif src:
        u["effectAsOf"] = {"source": src}
    u["statsAsOf"] = {"source": "official wiki", "patch": WIKI_PATCH}
    # cards released after the update can't predate it
    if u.get("race") in BALANCE_2026_11_30 and u.get("effect") and (u.get("releasedAt") or "") < "2026-12-01":
        u["recheck"] = {"since": "2026-11-30",
                        "note": f"The 30 Nov 2026 balance update changed {u['race']} cards; this text and these stats "
                                f"predate it. Check the card in game."}
    else:
        u.pop("recheck", None)
save(up, ud)
unit_by_id = {u["id"]: u for u in units}

# ---------------------------------------------------------------- spells
sp, sd, spells = load("spells")
n_spells = 0
for s in spells:
    i = s["id"]
    t = tx(f"spell:{i}", f"unit:{i}")
    if t and not s.get("text"):
        s["text"], s["textSource"] = t, TX
        n_spells += 1
    g = tx(f"spell:{i}_Gold", f"unit:{i}_Gold")
    if g and not s.get("goldenText"):
        s["goldenText"] = g
    tw = unit_by_id.get(i)  # Brew, Recall, Offering Spell, Link Spell ... also exist as unit records
    if tw and not s.get("text") and tw.get("effect"):
        s["text"], s["textSource"] = tw["effect"], tw.get("effectSource")
save(sp, sd)
spell_by_id = {s["id"]: s for s in spells}

# ---------------------------------------------------------------- items
ip, idata, items = load("items")
have = {it["id"] for it in items}
for i, kind, art in EXTRA_ITEMS:
    if i not in have and tx(f"unit:{i}"):
        rec = {"id": i, "name": T[f"unit:{i}"]["name"], "kind": kind, "isSummon": False,
               "image": f"/img/{art}.webp" if (IMG / f"{art}.webp").exists() else None,
               "source": "official Treasure keyword art list", "nameSource": TX}
        if (IMG / f"{art}_Gold.webp").exists():
            rec["imageGold"] = f"/img/{art}_Gold.webp"
        items.append(rec)
n_items = 0
for it in items:
    i = it["id"]
    a = alias_image(i)
    if a and not (ROOT / "public" / (it.get("image") or "x").lstrip("/")).exists():
        it["image"] = a
        if alias_image(i, True):
            it["imageGold"] = alias_image(i, True)
    tw_u, tw_s = unit_by_id.get(i), spell_by_id.get(i)
    if not it.get("text"):
        if tw_u and tw_u.get("effect"):
            it["text"], it["textSource"] = tw_u["effect"], tw_u.get("effectSource")
        elif tw_s and tw_s.get("text"):
            it["text"], it["textSource"] = tw_s["text"], tw_s.get("textSource")
        else:
            t = tx(f"unit:{i}", f"spell:{i}")
            if t:
                it["text"], it["textSource"] = t, TX
        n_items += bool(it.get("text"))
    if not it.get("goldenText"):
        g = (tw_u or {}).get("goldenEffect") or (tw_s or {}).get("goldenText") or tx(f"unit:{i}_Gold", f"spell:{i}_Gold")
        if g:
            it["goldenText"] = g
    if not it.get("text") and not (ROOT / "public" / (it.get("image") or "x").lstrip("/")).exists():
        it["dataNote"] = "No card art and no text for this record on the official wiki (probed cards/, spells/, treasures/, modules/)."
    if it.get("kind") == "keyword-spell" and not it.get("text") and it.get("keywordText"):
        it["keywordNote"] = "Card text not captured; the official keyword it grants is described in keywordText."
save(ip, idata)

print(f"transcriptions: filled {n_spells} spells, {n_units} units, {n_items} items with text; "
      f"{n_img} unit image paths fixed; "
      f"{sum(1 for u in units if u.get('recheck'))} units flagged for the 30 Nov 2026 balance update")
