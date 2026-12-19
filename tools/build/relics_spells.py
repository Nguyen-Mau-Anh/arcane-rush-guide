#!/usr/bin/env python3
"""Build relics / spells / items / seasons datasets for the Arcane Rush fan guide.

Run:  python3 -I tools/build/relics_spells.py

Inputs (read-only):
  tools/.cache/wiki_raw/*_{QK,K4,D4,tC,T4,He,Ml,Or,ak}.json   official wiki data blocks
  tools/.cache/wiki_bundle.js                                  official wiki bundle (dealer->SK map, wiki "now")
  tools/.cache/planner_data.json                               community data (arcanerushed.app)
  public/img/_manifest.json (optional) + public/img/**.webp    downloaded images

Outputs:
  src/data/relics.json  src/data/spells.json  src/data/items.json  src/data/seasons.json

Data model notes (derived from the official wiki data, see README section in seasons.json "notes"):
  * Relic ids come as Relic_<base>_lvl<K>. K = 1..7 is the relic *rarity level* of the old
    (pre-OVERHAUL) relic progression system: lvl1=SCRAP (no text in the data), lvl2=BASIC,
    lvl3=COMMON, lvl4=RARE, lvl5=EPIC, lvl6=LEGENDARY, lvl7=ANCIENT. The wiki's own text-template
    table (bundle const `ak`) lists exactly these 7 level names in this order.
    Relic_SK_<dealer>_<n> relics are dealer-exclusive "shopkeeper" relics with one EPIC level.
  * Since the OVERHAUL, relics are no longer upgraded/purchased: each month the game offers a fixed
    set of 4 relics per dealer (K4 "Relic_Seasonal_*"), always at lvl5 = EPIC (two exceptions use
    a lvl7 id that is itself an EPIC dealer variant).
  * `tier` on a relic = the shop tier (2..5) at which it is offered (you pick a relic of the new
    tier when you upgrade the shop - official Beginner Guide).
"""
from __future__ import annotations

import collections
import datetime as dt
import glob
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "tools" / ".cache"
RAW = CACHE / "wiki_raw"
IMG = ROOT / "public" / "img"
OUT = ROOT / "src" / "data"

RARITY_ORDER = ["SCRAP", "BASIC", "COMMON", "RARE", "EPIC", "LEGENDARY", "ANCIENT"]
MONTHS = {m.lower(): i for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July", "August",
     "September", "October", "November", "December"], 1)}
MONTH_ABBR = {k[:3]: v for k, v in MONTHS.items()}
MONTH_NAME = {v: k.capitalize() for k, v in MONTHS.items()}


# ---------------------------------------------------------------- loading
def raw(suffix: str):
    hits = sorted(glob.glob(str(RAW / f"*_{suffix}.json")))
    if not hits:
        raise SystemExit(f"missing wiki_raw block *_{suffix}.json")
    with open(hits[0], encoding="utf-8") as f:
        return json.load(f)


QK, K4, D4, TC, T4, HE, ML, OR, AK = (raw(s) for s in ["QK", "K4", "D4", "tC", "T4", "He", "Ml", "Or", "ak"])
BUNDLE = (CACHE / "wiki_bundle.js").read_text(encoding="utf-8")
PLANNER = json.loads((CACHE / "planner_data.json").read_text(encoding="utf-8"))
HE_BY_ID = {u["id"]: u for u in HE}

# ---------------------------------------------------------------- images
MANIFEST_PATH = IMG / "_manifest.json"
MANIFEST = None
if MANIFEST_PATH.exists():
    try:
        MANIFEST = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except Exception:
        MANIFEST = None
MANIFEST_KEYS = set((MANIFEST or {}).get("images", {}).keys())
IMAGE_LOG = {"verified": 0, "unverified": 0, "missing": []}


def image_for(*keys: str, required: bool = True):
    """Return '/img/<key>.webp' for the first key that exists (manifest or disk).

    With a manifest present the check is strict (None when nothing matches).
    Without a manifest (download still running) we fall back to the first candidate and count it
    as unverified, so re-running after the download finishes tightens the data.
    """
    for k in keys:
        if k in MANIFEST_KEYS or (IMG / f"{k}.webp").exists():
            IMAGE_LOG["verified"] += 1
            return f"/img/{k}.webp"
    if MANIFEST is None and required:
        IMAGE_LOG["unverified"] += 1
        return f"/img/{keys[0]}.webp"
    if required:
        IMAGE_LOG["missing"].append(keys[0])
    return None


# ---------------------------------------------------------------- helpers
def iso(ts: int | None):
    if ts is None:
        return None
    return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def clean_text(s: str | None):
    if s is None:
        return None
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", s).strip()


def strip_ext(p: str) -> str:
    return p.rsplit(".", 1)[0]


def mode(values):
    c = collections.Counter(values)
    return c.most_common(1)[0][0] if c else None


# dealers: route -> SK id (official bundle const), dealer meta from Ml
m = re.search(r"\{thunk:\"SK_1\",[^}]*\}", BUNDLE)
ROUTE_TO_SK = dict(re.findall(r"(\w+):\"(SK_\d+)\"", m.group(0))) if m else {}
SK_TO_ROUTE = {v: k for k, v in ROUTE_TO_SK.items()}
DEALERS = {d["routeName"]: d for d in ML}
RACE_TO_ROUTE = {r: d["routeName"] for d in ML for r in d["races"]}
PLANNER_KEY_TO_ROUTE = {d["dealerName"].replace(" ", ""): d["routeName"] for d in ML}

# wiki reference "now" (the wiki pins its clock to this value when computing current rotations)
m = re.search(r"R4=\"(\d{9,11})\"", BUNDLE)
WIKI_NOW = int(m.group(1)) if m else None

# text templates (ak): {name: {level: [(special, replaced)]}}
AK_TEMPLATES = collections.defaultdict(dict)
for a in AK:
    for t in a["text"]:
        AK_TEMPLATES[a["name"].strip()].setdefault(t["level"], []).append((t["special_text"], t["replaced_text"]))


def apply_templates(name: str, rarity: str | None, text: str | None):
    if not text or not rarity:
        return text
    for special, repl in AK_TEMPLATES.get(name.strip(), {}).get(rarity, []):
        text = text.replace(special, repl)
    return text


# ---------------------------------------------------------------- month / season helpers
def month_key_from_ts(start: int, end: int) -> str:
    mid = dt.datetime.fromtimestamp((start + end) // 2, dt.timezone.utc)
    return f"{mid.year:04d}-{mid.month:02d}"


def decode_season_name(key: str | None):
    if not key:
        return None
    tail = key.replace("text_spell_seasonal_", "").lower()
    if tail in MONTHS:
        return tail.capitalize()
    if tail[:3] in MONTH_ABBR:
        return MONTH_NAME[MONTH_ABBR[tail[:3]]]
    return tail.capitalize()


PLANNER_SEASON = PLANNER.get("season") or {}


def season_number(month_key: str):
    """Infer season number: monthly seasons anchored on the planner's current season."""
    started = PLANNER_SEASON.get("started")
    num = PLANNER_SEASON.get("id")
    if not started or num is None:
        return None
    ay, am = int(started[:4]), int(started[5:7])
    y, mth = int(month_key[:4]), int(month_key[5:7])
    n = num - ((ay - y) * 12 + (am - mth))
    return n if n >= 1 else None


# =========================================================================== RELIC ROTATIONS (K4)
relic_rotations = []
level_id_rotations = collections.defaultdict(list)  # relic level id -> [(rotation, route)]
for r in K4:
    sc = r["scheduleConfig"]
    start, end = sc["startTime"], sc["startTime"] + sc["duration"]
    mk = month_key_from_ts(start, end)
    by_dealer = {}
    for sk in r["shopkeeperRelics"]:
        route = SK_TO_ROUTE.get(sk["shopkeeperId"], sk["shopkeeperId"])
        by_dealer[route] = sk["relicIds"]
        for rid in sk["relicIds"]:
            level_id_rotations[rid].append((r["id"], route, mk))
    relic_rotations.append({
        "id": r["id"], "month": mk, "start": iso(start), "end": iso(end),
        "startUnix": start, "endUnix": end, "durationDays": round(sc["duration"] / 86400, 2),
        "dealers": by_dealer,
    })

# =========================================================================== RELICS
def base_of(rid: str) -> str:
    return rid.split("_lvl")[0]


def level_of(rid: str):
    return int(rid.split("_lvl")[1]) if "_lvl" in rid else None


groups = collections.OrderedDict()
for r in QK:
    groups.setdefault(base_of(r["id"]), []).append(r)

# community indexes
planner_relic_by_name = collections.defaultdict(list)  # name -> [(route, rec)]
for dkey, lst in (PLANNER.get("relics") or {}).items():
    for rec in lst:
        planner_relic_by_name[rec["name"].strip().lower()].append((PLANNER_KEY_TO_ROUTE.get(dkey, dkey.lower()), rec))
book = (PLANNER.get("book") or {}).get("relics") or {}
book_by_key = {}
for race in book.get("races", []):
    for rec in race.get("relics", []):
        book_by_key[rec["key"]] = (PLANNER_KEY_TO_ROUTE.get(race["dealer"], race["dealer"].lower()), rec)

relics = []
for base, lvls in groups.items():
    lvls = sorted(lvls, key=lambda x: (level_of(x["id"]) or 0))
    canon = next((x for x in lvls if level_of(x["id"]) == 5), None) or (lvls[0] if len(lvls) == 1 else None)
    if canon is None:
        canon = next((x for x in lvls if x["sub_data"]), lvls[0])
    name = canon["title"].strip()
    race = mode(x["race"] for x in lvls)
    shop_tier = canon["tier"]
    base_img_name = canon.get("image_name")
    levels = []
    for x in lvls:
        k = level_of(x["id"])
        sd = x["sub_data"][0] if x["sub_data"] else None
        rarity = sd["col1"] if sd else ("SCRAP" if k == 1 else None)
        text = clean_text(apply_templates(name, rarity, sd["col2"])) if sd else None
        lv = {"id": x["id"], "level": k, "rarity": rarity, "text": text, "tier": x["tier"]}
        if not sd and k == 1:
            lv["rarityInferred"] = True  # SCRAP level carries no effect text in the official data
        if x["race"] != race:
            lv["race"] = x["race"]
        if x.get("image_name") and x["image_name"] != base_img_name:
            lv["image"] = image_for(strip_ext(x["image_name"].replace("/assets/img/", "")), required=False)
        rots = level_id_rotations.get(x["id"])
        if rots:
            lv["rotations"] = sorted({rid for rid, _, _ in rots})
        levels.append(lv)
    rot_entries = [(rid, route, mk, lid) for lid in [x["id"] for x in lvls] for rid, route, mk in level_id_rotations.get(lid, [])]
    rotations = sorted({e[0] for e in rot_entries}, key=lambda rid: next(r["startUnix"] for r in relic_rotations if r["id"] == rid))
    rotation_detail = sorted(
        [{"rotation": rid, "month": mk, "dealer": route, "levelId": lid} for rid, route, mk, lid in rot_entries],
        key=lambda e: (e["month"], e["dealer"]))
    route = RACE_TO_ROUTE.get(race)
    kind = "dealer-exclusive" if base.startswith("Relic_SK_") else "rarity-levels"
    m_pref = re.match(r"Relic_(S\d+)_", base)
    # community match: book key first, then planner list by name (prefer same dealer)
    community = None
    bk = book_by_key.get(base)
    cand = planner_relic_by_name.get(name.lower(), [])
    dealers_of_relic = {e["dealer"] for e in rotation_detail} | ({route} if route else set())
    pr = next((rec for rt, rec in cand if rt in dealers_of_relic), None)
    if pr and len([b for b, g in groups.items() if g[0]["title"].strip().lower() == name.lower()]) > 1:
        # ambiguous title: accept only if this base is the one in the planner's current-season rotation
        cur_rot = next((r for r in relic_rotations if PLANNER_SEASON.get("started") and r["month"] == PLANNER_SEASON["started"][:7]), None)
        in_cur = cur_rot and any(base_of(i) == base for ids in cur_rot["dealers"].values() for i in ids)
        if not in_cur:
            pr = None
    if bk or pr:
        community = {"source": "https://arcanerushed.app"}
        if pr:
            community.update({"plannerId": pr.get("id"), "tier": pr.get("tier"), "shopTier": pr.get("shopTier"),
                              "cost": pr.get("cost")})
        if bk:
            b_route, brec = bk
            community.update({"bookTier": brec.get("tier"), "tags": brec.get("tags") or [],
                              "periods": brec.get("periods") or [], "activeInBook": brec.get("active"),
                              "bookDealer": b_route, "bookSource": book.get("source") or (PLANNER.get("book") or {}).get("source")})
    relics.append({
        "id": base,
        "name": name,
        "race": race,
        "dealer": route,
        "dealerName": DEALERS[route]["dealerName"] if route in DEALERS else None,
        "shopTier": shop_tier,
        "kind": kind,
        "idPrefix": m_pref.group(1) if m_pref else None,
        "levels": levels,
        "image": image_for(strip_ext(base_img_name.replace("/assets/img/", ""))) if base_img_name else None,
        "rotations": rotations,
        "rotationDetail": rotation_detail,
        "community": community,
    })

# relics that share a display name (old base vs re-issued S-prefixed / dealer-exclusive versions)
_by_name = collections.defaultdict(list)
for r in relics:
    _by_name[r["name"].lower()].append(r["id"])
for r in relics:
    others = [i for i in _by_name[r["name"].lower()] if i != r["id"]]
    r["sameNameAs"] = others

# =========================================================================== SPELL ROTATIONS (D4)
spell_rotations = []
spell_rot_index = collections.defaultdict(list)
TC_BY_ID = {s["id"]: s for s in TC}
for r in D4:
    mk = month_key_from_ts(r["startTime"], r["endTime"])
    wk = re.search(r"_w(\d+)$", r["id"])
    by_rarity = collections.Counter(TC_BY_ID.get(s, {}).get("rarity") for s in r["spellIds"])
    spell_rotations.append({
        "id": r["id"], "seasonNameKey": r.get("seasonName"), "name": decode_season_name(r.get("seasonName")),
        "month": mk, "week": int(wk.group(1)) if wk else None,
        "start": iso(r["startTime"]), "end": iso(r["endTime"]), "startUnix": r["startTime"], "endUnix": r["endTime"],
        "durationDays": round(r["duration"] / 86400, 2),
        "spellIds": r["spellIds"], "spellWeights": r.get("spellWeights") or {},
        "rarityCounts": {k: by_rarity[k] for k in RARITY_ORDER if by_rarity.get(k)},
    })
    for s in r["spellIds"]:
        spell_rot_index[s].append(r["id"])

# =========================================================================== SPELLS
KW_DESC = {o["title"].strip(): clean_text(o["description"]) for o in OR}
spells = []
for s in TC:
    rots = spell_rot_index.get(s["id"], [])
    rot_objs = [r for r in spell_rotations if r["id"] in rots]
    spells.append({
        "id": s["id"], "name": s["name"].strip(), "category": "dealer-spell", "rarity": s["rarity"],
        "text": None, "textSource": None,
        "image": image_for(f"items/Card_{s['id']}"),
        "rotations": rots,
        "months": sorted({r["month"] for r in rot_objs}),
        "firstSeen": min((r["start"] for r in rot_objs), default=None),
        "lastSeen": max((r["end"] for r in rot_objs), default=None),
    })

# other (in-run) spells generated by units / relics
OTHER_SPELL_KEYWORD = {
    "SA_1": "Augment", "Spell_Augment": "Augment", "Spell_MegaModAugment": "MegaMods",
    "Spell_Brew": "Cheers", "Spell_Brew_Splash": "Cheers", "Spell_Toggle_Link": "Link",
    "Spell_Offering": "Sacrifice", "Card_Blessing_Spell": None, "Spell_Recall": None,
}
# Official keyword descriptions that literally ARE the spell's effect (not merely related)
OFFICIAL_SPELL_TEXT = {"SA_1": "Augment", "Spell_Augment": "Augment"}
seen = set()
for t in T4:
    i = t["id"]
    if not (i.startswith("Spell_") or i == "SA_1" or i == "Card_Blessing_Spell" or i.endswith("_FS")):
        continue
    if i in seen:
        continue
    seen.add(i)
    he = HE_BY_ID.get(i, {})
    if i.endswith("_FS"):
        cat = "focus-spell"
    elif i.startswith("Spell_Relic_"):
        cat = "relic-spell"
    else:
        cat = "generated-spell"
    rec = {"id": i, "name": t["name"].strip(), "category": cat, "rarity": he.get("rarity"),
           "text": None, "textSource": None,
           "image": image_for(f"items/{i}", f"cards/{i}"),
           "rotations": [], "months": [], "firstSeen": None, "lastSeen": None}
    if i in OFFICIAL_SPELL_TEXT:
        rec["text"] = KW_DESC.get(OFFICIAL_SPELL_TEXT[i])
        rec["textSource"] = f"official-keyword:{OFFICIAL_SPELL_TEXT[i]}"
    kw = OTHER_SPELL_KEYWORD.get(i)
    if kw:
        rec["relatedKeyword"] = kw
    if cat == "focus-spell":
        parent = i[:-3]
        rec["relatedKeyword"] = "Focus"
        rec["parentUnit"] = parent
        rec["dealer"] = SK_TO_ROUTE.get("_".join(parent.split("_")[:2]))
    if cat == "relic-spell":
        rid = i.replace("Spell_", "", 1)
        rec["relatedRelic"] = rid if rid in groups else None
    if he.get("tier") and cat == "relic-spell":
        rec["tier"] = he.get("tier")
    if he.get("raceType"):
        rec["race"] = he["raceType"]
    if he.get("cardLabels"):
        rec["labels"] = he["cardLabels"]
    gold = image_for(f"items/{i}_Gold", f"cards/{i}_Gold", required=False)
    if gold:
        rec["imageGold"] = gold
    spells.append(rec)

# --------------------------------------------------------------------------- GENERATED SPELLS FROM OTHER SOURCES
# Spells that card text hands out constantly ("get a Coin Spell", "get a Triple Reward", keyword spells) live in the
# wiki's item table, not its spell table. Add them to spells.json so guides can [[spell:]]-link them. They stay in
# items.json too. Text is only set from an official source; the source is recorded in textSource.
by_relic_id = {r["id"]: r for r in relics}


def quoted_spell(relic_id):
    """The text inside 'Get a spell: "..."' on a relic's first level that has it (official relic text)."""
    r = by_relic_id.get(relic_id)
    for lv in (r or {}).get("levels", []):
        m = re.search(r'[Gg]et (?:a )?spell: "([^"]+)"', lv.get("text") or "")
        if m:
            return m.group(1)
    return None


for rec in spells:
    if rec["category"] == "relic-spell" and not rec["text"] and rec.get("relatedRelic"):
        q = quoted_spell(rec["relatedRelic"])
        if q:
            rec["text"], rec["textSource"] = q, f"official relic text ({rec['relatedRelic']})"

BEGINNER_URL = "https://wiki.arcanerush.geargames.com/guide/beginner"
EXTRA_SPELLS = [
    # id, category, extra fields
    ("Comsumable_Gold_Coin", "generated-spell", {}),
    ("Comsumable_Discover", "generated-spell", {
        "variants": ["Comsumable_Discover_Tier_4", "Comsumable_Golden_Discover"],
        "text": "Discover a unit of your current Shop Tier +1.",
        "textSource": "official Beginner Guide (Merging Units): deploying a golden unit creates a Discover spell of "
                      "your current shop tier +1; hero Rorik Goldvein's text calls that reward a Triple Reward",
        "textSourceUrl": BEGINNER_URL}),
]
EXTRA_SPELLS += [(t["id"], "keyword-spell", {}) for t in T4 if t["id"].startswith("Give_Keyword_")]
spell_ids = {x["id"] for x in spells}
for i, cat, extra in EXTRA_SPELLS:
    t = next((x for x in T4 if x["id"] == i), None)
    if not t or i in spell_ids:
        continue
    he = HE_BY_ID.get(i, {})
    rec = {"id": i, "name": t["name"].strip(), "category": cat, "rarity": he.get("rarity"),
           "text": None, "textSource": None,
           "image": image_for(f"items/{i}", f"cards/{i}", required=False),
           "rotations": [], "months": [], "firstSeen": None, "lastSeen": None, "alsoInItems": True}
    if cat == "keyword-spell":
        kw = i.replace("Give_Keyword_", "")
        rec["relatedKeyword"] = kw
        rec["keywordText"] = KW_DESC.get(kw)
    if he.get("raceType"):
        rec["race"] = he["raceType"]
    if he.get("cardLabels"):
        rec["labels"] = he["cardLabels"]
    rec.update(extra)
    gold = image_for(f"items/{i}_Gold", f"cards/{i}_Gold", required=False)
    if gold:
        rec["imageGold"] = gold
    spells.append(rec)

# =========================================================================== ITEMS
def item_kind(i: str, he: dict) -> str:
    labels = he.get("cardLabels") or []
    if i.startswith("TC_") or "BaewatchTreasure" in labels:
        return "baewatch-treasure"
    if i.startswith("Treasure_Chest") or "TreasureChest" in labels:
        return "treasure"
    if i.startswith("Trap_"):
        return "trap"
    if i.startswith("M_MD_"):
        return "megamod"
    if i.startswith("MD_"):
        return "module"
    if i.startswith("GD_"):
        return "guardian"
    if i.startswith("PA_"):
        return "paragon"
    if i.startswith("Comsumable_"):
        return "consumable"
    if i.startswith("Give_Keyword_"):
        return "keyword-spell"
    if i.startswith("Card_Relic_"):
        return "relic-card"
    if "doggo" in i or i.startswith("Neutral_"):
        return "summon-token"
    return "other"


def is_spell_id(i: str) -> bool:
    return i.startswith(("Spell_", "Card_Dealer_Spell_")) or i in ("SA_1", "Card_Blessing_Spell") or i.endswith("_FS")


items = []
item_ids = []
for t in T4:
    i = t["id"]
    if re.fullmatch(r"SK_\d+_\d+_\d+", i) or is_spell_id(i):
        continue
    item_ids.append((i, t))
for u in HE:  # He-only non-unit entries (e.g. Pieces of Eight)
    if not u["id"].startswith("SK_") and not u["id"].endswith("_Gold") and u["id"] not in {x[0] for x in item_ids} \
            and not is_spell_id(u["id"]):
        item_ids.append((u["id"], {"id": u["id"], "name": u["originalName"]}))

for i, t in item_ids:
    he = HE_BY_ID.get(i, {})
    kind = item_kind(i, he)
    rec = {
        "id": i, "name": (t.get("name") or he.get("originalName") or i).strip(), "kind": kind,
        "isSummon": bool(t.get("isSummonCard", he.get("isSummonCard", False))),
        "image": image_for(f"items/{i}", f"cards/{i}"),
        "source": "T4" if any(x["id"] == i for x in T4) else "He",
    }
    gold = image_for(f"items/{i}_Gold", f"cards/{i}_Gold", required=False)
    if gold:
        rec["imageGold"] = gold
    if he:
        rec["race"] = he.get("raceType")
        rec["tier"] = he.get("tier")
        rec["rarity"] = he.get("rarity")
        if he.get("cardKeyWords"):
            rec["keywords"] = he["cardKeyWords"]
        if he.get("cardLabels"):
            rec["labels"] = he["cardLabels"]
        ld = (he.get("levelData") or [None])[0]
        if ld and (ld.get("attack") or ld.get("defend")):
            rec["stats"] = {"attack": ld["attack"], "hp": ld["defend"],
                            "attackGold": ld["attack_Gold"], "hpGold": ld["defend_Gold"]}
    if kind == "keyword-spell":
        kw = i.replace("Give_Keyword_", "")
        rec["relatedKeyword"] = kw
        rec["keywordText"] = KW_DESC.get(kw)
    if kind == "relic-card":
        rid = i.replace("Card_", "", 1)
        rec["relatedRelic"] = rid if rid in groups else None
    if "playtest" in i:
        rec["note"] = "playtest variant id"
    items.append(rec)

# =========================================================================== SEASONS
month_keys = sorted({r["month"] for r in relic_rotations} | {r["month"] for r in spell_rotations})
cur_spell = [r["id"] for r in spell_rotations if WIKI_NOW and r["startUnix"] <= WIKI_NOW <= r["endUnix"]]
cur_relic = [r["id"] for r in relic_rotations if WIKI_NOW and r["startUnix"] <= WIKI_NOW <= r["endUnix"]]
months = []
for mk in month_keys:
    rr = next((r for r in relic_rotations if r["month"] == mk), None)
    sr = [r for r in spell_rotations if r["month"] == mk]
    y, mo = int(mk[:4]), int(mk[5:])
    months.append({
        "month": mk,
        "name": f"{MONTH_NAME[mo]} {y}",
        "seasonNumber": season_number(mk),
        "relicRotation": rr["id"] if rr else None,
        "spellRotations": [r["id"] for r in sr],
        "dealersWithRelics": sorted(rr["dealers"].keys()) if rr else [],
        "start": min([x["start"] for x in ([rr] if rr else []) + sr]),
        "end": max([x["end"] for x in ([rr] if rr else []) + sr]),
    })

overlaps = []
srt = sorted(spell_rotations, key=lambda r: r["startUnix"])
for a, b in zip(srt, srt[1:]):
    if b["startUnix"] < a["endUnix"]:
        overlaps.append({"a": a["id"], "b": b["id"], "overlapHours": round((a["endUnix"] - b["startUnix"]) / 3600, 2)})
    elif b["startUnix"] > a["endUnix"]:
        overlaps.append({"a": a["id"], "b": b["id"], "gapHours": round((b["startUnix"] - a["endUnix"]) / 3600, 2)})

seasons = {
    "wikiReferenceTime": {"unix": WIKI_NOW, "iso": iso(WIKI_NOW),
                          "note": "The official wiki pins its clock to this value (bundle const R4) to decide which rotation is current."},
    "currentAtWikiReference": {"spellRotations": cur_spell, "relicRotations": cur_relic},
    "months": months,
    "relicRotations": relic_rotations,
    "spellRotations": spell_rotations,
    "spellRotationBoundaryIrregularities": overlaps,
    "planner": {
        "source": "https://arcanerushed.app",
        "season": PLANNER_SEASON,
        "bookRelicPeriods": book.get("periods", []),
        "bookCurrentPeriod": book.get("current"),
        "bookSource": (PLANNER.get("book") or {}).get("source"),
        "bookSyncedAt": (PLANNER.get("book") or {}).get("syncedAt"),
        "bookAppVersion": (PLANNER.get("book") or {}).get("appVersion"),
    },
    "notes": [
        "Season numbers are inferred: seasons are monthly and anchored on the community planner's "
        f"'{PLANNER_SEASON.get('name')}' starting {PLANNER_SEASON.get('started')}. This agrees with the official OVERHAUL FAQ "
        "(first new Dealer in 'Season 3 in June'; Fiddle/SK_4 first appears in the June relic rotation).",
        "Spells: all players share a pool of 18 Dealer Spells per rotation (official 'Spells' entry). "
        "Since June the spell pool rotates weekly (_w1.._w4); April and May used one pool for the whole month.",
        "Every spell in every rotation has spellWeight 3 in the official data (uniform odds).",
        "Relics: each month every faction dealer offers exactly 4 relics (K4 rotations), always at lvl5 = EPIC. "
        "Jingle Jack (neutral) has no relics. Fiddle joined in June, Elyra in November.",
        "Spell and relic purchase/upgrade progression was removed in the OVERHAUL (official OVERHAUL FAQ); "
        "the lvl1..lvl7 relic rarity levels are legacy data kept by the wiki.",
    ],
}

# =========================================================================== WRITE + VALIDATE
OUT.mkdir(parents=True, exist_ok=True)


def dump(name, data):
    with open(OUT / name, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


dump("relics.json", relics)
dump("spells.json", spells)
dump("items.json", items)
dump("seasons.json", seasons)

# ---- validation
problems = []
if len(relics) != len(groups):
    problems.append("relic count mismatch")
if sum(len(r["levels"]) for r in relics) != len(QK):
    problems.append("relic level count mismatch")
for r in relics:
    for lv in r["levels"]:
        if lv["rarity"] not in RARITY_ORDER:
            problems.append(f"bad rarity {lv['id']}")
        if lv["rarity"] != "SCRAP" and not lv["text"]:
            problems.append(f"missing relic text {lv['id']}")
    if not r["dealer"]:
        problems.append(f"no dealer for {r['id']} ({r['race']})")
    if not r["image"]:
        problems.append(f"no image {r['id']}")
all_k4 = {i for rr in relic_rotations for ids in rr["dealers"].values() for i in ids}
covered = {lv["id"] for r in relics for lv in r["levels"] if lv.get("rotations")}
if all_k4 - covered:
    problems.append(f"K4 ids not linked: {sorted(all_k4 - covered)}")
dealer_spells = [s for s in spells if s["category"] == "dealer-spell"]
if len(dealer_spells) != len(TC):
    problems.append("dealer spell count mismatch")
all_d4 = {s for r in D4 for s in r["spellIds"]}
if all_d4 - {s["id"] for s in dealer_spells}:
    problems.append("D4 spells missing from spells.json")
no_text = [s for s in spells if not s["text"]]
t4_nonunit = [t for t in T4 if not re.fullmatch(r"SK_\d+_\d+_\d+", t["id"])]
accounted = {s["id"] for s in spells} | {"Card_" + s["id"] for s in dealer_spells} | {i["id"] for i in items}
missing_t4 = [t["id"] for t in t4_nonunit if t["id"] not in accounted]
if missing_t4:
    problems.append(f"T4 ids unaccounted: {missing_t4}")

print(json.dumps({
    "relics": len(relics), "relicLevels": sum(len(r["levels"]) for r in relics),
    "relicKinds": collections.Counter(r["kind"] for r in relics),
    "relicsWithCommunity": sum(1 for r in relics if r["community"]),
    "relicsEverRotated": sum(1 for r in relics if r["rotations"]),
    "spells": len(spells), "spellCategories": collections.Counter(s["category"] for s in spells),
    "dealerSpellsEverRotated": sum(1 for s in dealer_spells if s["rotations"]),
    "spellsWithoutText": len(no_text),
    "items": len(items), "itemKinds": collections.Counter(i["kind"] for i in items),
    "relicRotations": len(relic_rotations), "spellRotations": len(spell_rotations), "months": len(months),
    "manifestPresent": MANIFEST is not None, "images": {k: (v if k != "missing" else len(v)) for k, v in IMAGE_LOG.items()},
    "missingImages": IMAGE_LOG["missing"][:50],
    "problems": problems,
}, indent=1, default=dict))
