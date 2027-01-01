"""Build src/data/heroes.json — every hero (Commander) from the official wiki, joined with community ratings.

Sources (read-only):
  tools/.cache/wiki_raw/*_JK.json   official heroes (546)
  tools/.cache/wiki_raw/*_Ml.json   official dealers (route, display name, races)
  tools/.cache/planner_data.json    community fan tool (arcanerushed.app): heroes{Dealer:[...]}, heroPicks{plannerId: note}
  public/img/_manifest.json         image manifest (optional; used to validate image paths)

Run: python3 -I tools/build/heroes.py
Official data always wins; community data is attached under `community` only.
"""
import glob
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "tools" / ".cache" / "wiki_raw"
PLANNER = ROOT / "tools" / ".cache" / "planner_data.json"
MANIFEST = ROOT / "public" / "img" / "_manifest.json"
IMG_DIR = ROOT / "public" / "img"
OUT = ROOT / "src" / "data" / "heroes.json"

RARITY_ORDER = ["COMMON", "RARE", "EPIC", "LEGENDARY"]
PLACEHOLDER = "{specific_card_name}"


def load_raw(suffix):
    hits = sorted(glob.glob(str(RAW / f"*_{suffix}.json")))
    if not hits:
        sys.exit(f"missing wiki_raw block *_{suffix}.json")
    return json.loads(Path(hits[0]).read_text(encoding="utf-8"))


def clean(s):
    """Collapse whitespace (the wiki has trailing spaces and one embedded newline in names)."""
    return re.sub(r"\s+", " ", s or "").strip()


def id_group(hid):
    """Commander_<n> = original/base pool; Commander_S<season>_<n> = added in that season;
    Commander_SK_<dealerNo>_<n> = dealer-numbered hero (SK_<n> is the same dealer number used by unit ids)."""
    m = re.fullmatch(r"Commander_SK_(\d+)_(\d+)", hid)
    if m:
        return {"group": "dealer", "season": None, "dealerNo": int(m.group(1))}
    m = re.fullmatch(r"Commander_S(\d+)_(\d+)", hid)
    if m:
        return {"group": "season", "season": int(m.group(1)), "dealerNo": None}
    if re.fullmatch(r"Commander_\d+", hid):
        return {"group": "base", "season": None, "dealerNo": None}
    return {"group": "other", "season": None, "dealerNo": None}


def main():
    JK = load_raw("JK")
    Ml = load_raw("Ml")
    planner = json.loads(PLANNER.read_text(encoding="utf-8")) if PLANNER.exists() else {}
    manifest = None
    if MANIFEST.exists():
        try:
            manifest = json.loads(MANIFEST.read_text(encoding="utf-8")).get("images", {})
        except (ValueError, AttributeError):
            manifest = None

    dealers = {d["routeName"]: d for d in Ml}
    dealer_order = [d["routeName"] for d in Ml]

    # community index: (normalized name, route) -> planner hero
    comm = {}
    for dealer_name, lst in (planner.get("heroes") or {}).items():
        route = next((r for r, d in dealers.items() if d["dealerName"].lower() == dealer_name.lower()), dealer_name.lower())
        for x in lst:
            comm[(clean(x["name"]).lower(), route)] = x
    picks = planner.get("heroPicks") or {}

    # Hero grades are player votes and the planner can ship them all blank (seen on the first day of Season 10).
    # Then keep the last grades we built, marked tierStale, instead of wiping them.
    kept_tiers = {}
    if comm and not any(x.get("htier") for x in comm.values()) and OUT.exists():
        kept_tiers = {h["id"]: h["community"]["tier"] for h in json.loads(OUT.read_text(encoding="utf-8"))["heroes"]
                      if (h.get("community") or {}).get("tier")}
        print(f"planner has no hero grades: kept {len(kept_tiers)} earlier ones, marked tierStale")

    heroes, problems = [], []
    used_comm = set()
    for h in JK:
        cats = h.get("categories") or []
        if len(cats) > 1:
            problems.append(f"{h['id']}: multiple categories {cats}")
        route = cats[0] if cats else None
        if route is not None and route not in dealers:
            problems.append(f"{h['id']}: unknown dealer route {route}")
        name = clean(h["name"])
        text = clean(h["abilityDescription"])
        grp = id_group(h["id"])

        community = None
        x = comm.get((name.lower(), route)) if route else None
        if x is not None:
            used_comm.add((name.lower(), route))
            community = {
                "plannerId": x["id"],
                "tier": x.get("htier") or None,
                "score": x.get("score"),
                "why": list(x.get("why") or []),
                "recommended": bool(x.get("rec")),
                "pickNote": picks.get(str(x["id"])),
            }
            if h["id"] in kept_tiers:
                community["tier"] = kept_tiers[h["id"]]
                community["tierStale"] = True
            if PLACEHOLDER in text and x.get("text"):
                # official text keeps a template slot; the community tool shows the resolved card name
                community["resolvedText"] = clean(x["text"])
        elif route:
            problems.append(f"{h['id']} {name}: no community match for dealer {route}")

        img_key = f"heroes/{h['id']}"
        if manifest is not None:
            img_ok = img_key in manifest
        else:
            img_ok = (IMG_DIR / f"{img_key}.webp").exists() or None  # None = not verifiable yet

        heroes.append({
            "id": h["id"],
            "name": name,
            "rarity": h["rarity"],
            "dealer": route,
            "dealerName": dealers[route]["dealerName"] if route in dealers else None,
            "race": (dealers[route]["races"][0] if route in dealers and dealers[route]["races"] else None),
            "abilityType": h["abilityType"],
            "abilityName": clean(h["abilityName"]),
            "abilityText": text,
            "hasCardPlaceholder": PLACEHOLDER in text,
            "goldCost": h["goldCost"],
            "abilityIcon": h["abilityIcon"],
            "image": f"/img/{img_key}.webp",
            "imageAvailable": img_ok,
            "idGroup": grp["group"],
            "season": grp["season"],
            "dealerNo": grp["dealerNo"],
            "community": community,
        })

    unused = [k for k in comm if k not in used_comm]
    for k in unused:
        problems.append(f"community hero not matched to wiki: {k}")

    def sort_key(r):
        d = dealer_order.index(r["dealer"]) if r["dealer"] in dealer_order else len(dealer_order)
        return (d, RARITY_ORDER.index(r["rarity"]) if r["rarity"] in RARITY_ORDER else 9, r["name"].lower(), r["id"])

    heroes.sort(key=sort_key)

    by_dealer = Counter(r["dealer"] or "_unassigned" for r in heroes)
    by_rarity = Counter(r["rarity"] for r in heroes)
    by_dealer_rarity = {}
    for r in heroes:
        by_dealer_rarity.setdefault(r["dealer"] or "_unassigned", Counter())[r["rarity"]] += 1
    meta = {
        "source": "https://wiki.arcanerush.geargames.com (official hero list); community ratings from https://arcanerushed.app",
        "notes": [
            "dealer=null: the official wiki lists the hero with no dealer category, so it never appears on any dealer page there.",
            "abilityIcon is 'Ability_1' for every hero and is not rendered by the official wiki; no image exists for it.",
            "abilityText is the official wording; community.resolvedText fills {specific_card_name} templates as shown by the community tool.",
            "season = the season prefix in the hero id (Commander_S<season>_<n>), i.e. the release batch, not a rotation window.",
        ],
        "total": len(heroes),
        "byDealer": dict(by_dealer),
        "byRarity": {k: by_rarity[k] for k in RARITY_ORDER if k in by_rarity},
        "byDealerRarity": {d: {k: c[k] for k in RARITY_ORDER if k in c} for d, c in by_dealer_rarity.items()},
        "byAbilityType": dict(Counter(r["abilityType"] for r in heroes)),
        "byIdGroup": dict(Counter(r["idGroup"] for r in heroes)),
        "bySeason": {str(k): v for k, v in sorted(Counter(r["season"] for r in heroes if r["season"]).items())},
        "withCommunity": sum(1 for r in heroes if r["community"]),
        "withPickNote": sum(1 for r in heroes if r["community"] and r["community"]["pickNote"]),
        "imageCheck": "manifest" if manifest is not None else "filesystem",
        "imagesMissing": [r["id"] for r in heroes if r["imageAvailable"] is False],
        "imagesUnverified": sum(1 for r in heroes if r["imageAvailable"] is None),
    }

    # validation
    ids = [r["id"] for r in heroes]
    assert len(ids) == len(set(ids)), "duplicate hero ids"
    assert len(heroes) == len(JK)
    for r in heroes:
        for f in ("id", "name", "rarity", "abilityType", "abilityName", "abilityText", "abilityIcon", "image"):
            assert r[f], f"{r['id']}: empty {f}"
        assert isinstance(r["goldCost"], int)
        assert r["rarity"] in RARITY_ORDER, r["rarity"]
        assert r["abilityType"] in ("Passive", "Active"), r["abilityType"]

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"meta": meta, "heroes": heroes}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(heroes)} heroes")
    print("byDealer", dict(by_dealer))
    print("byRarity", meta["byRarity"], "abilityType", meta["byAbilityType"], "idGroup", meta["byIdGroup"])
    print(f"community {meta['withCommunity']} pickNotes {meta['withPickNote']} imageCheck={meta['imageCheck']} "
          f"missing={len(meta['imagesMissing'])} unverified={meta['imagesUnverified']}")
    for p in problems:
        print("WARN", p)


if __name__ == "__main__":
    main()
