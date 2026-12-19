"""Build src/data/units.json and src/data/unit_families.json.

Sources (all read-only, under tools/.cache):
  wiki_raw/*_He.json   official wiki card records (units, tokens, modules, focus spells, ...)
  wiki_raw/*_ao.json   official dealer card lists keyed SK_<n> (what the wiki lists per dealer)
  wiki_raw/*_Ml.json   official dealers (routeName, races)
  wiki_raw/*_BS.json   official event packs (cardIds)
  wiki_bundle.js       official wiki bundle: route->SK mapping literal `{thunk:"SK_1",...}`
  planner_data.json    community data (arcanerushed.app): effect text, golden effect, community tier
  public/img/_manifest.json (optional) image download manifest

Run: python3 -I tools/build/units.py   (stdlib only, idempotent)

ID scheme (verified against the wiki bundle and the official Overhaul FAQ):
  SK_<dealerNo>_<family>_<version>
    dealerNo : the dealer ("shopkeeper"); mapping route->SK_n is a literal in the wiki bundle.
    family   : one of the dealer's unit slots. Families 1-20 are the 20 units every dealer
               fields ("Dealers have a fixed loadout of 20 units, each with 5+ unique cards").
               Families 21+ hold summoned tokens (isSummonCard) that never sit in the shop.
    version  : a collectible card variant of that unit. All versions of a family share
               shop tier and base stats; they differ in rarity, name and effect. The player
               equips exactly one version per family in the Dealer's UNITS screen.
"""
import datetime
import glob
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "tools" / ".cache"
RAW = CACHE / "wiki_raw"
OUT = ROOT / "src" / "data"
MANIFEST = ROOT / "public" / "img" / "_manifest.json"
IMG_DIR = ROOT / "public" / "img"

SK_RE = re.compile(r"^SK_(\d+)_(\d+)_(\d+)$")
FS_RE = re.compile(r"^(SK_\d+_\d+_\d+)_FS$")


def raw(suffix):
    files = glob.glob(str(RAW / f"*_{suffix}.json"))
    if len(files) != 1:
        sys.exit(f"expected exactly one *_{suffix}.json, found {files}")
    return json.loads(Path(files[0]).read_text(encoding="utf-8"))


def norm(s):
    """Normalise typographic quotes/whitespace for name matching."""
    return re.sub(r"\s+", " ", (s or "").replace("‘", "'").replace("’", "'")
                  .replace("“", '"').replace("”", '"')).strip().lower()


def title_rarity(r):
    return r.capitalize() if r else None


def common_run(names):
    """Longest run of consecutive words present in every name, compared case-insensitively
    with quotes normalised. Tries whitespace tokens, then whitespace+hyphen tokens; returns the
    matching span of the first name's original text (so "Purr-fect" keeps its hyphen).
    Runs with no letters (e.g. "9000") are rejected."""
    best = ""
    for splitter in (r"[^\s]+", r"[^\s-]+"):
        spans = [[(m.start(), m.end()) for m in re.finditer(splitter, n)] for n in names]
        low = [[norm(n[x:y]) for x, y in sp] for n, sp in zip(names, spans)]
        first = low[0]
        for ln in range(len(first), 0, -1):
            hit = None
            for i in range(len(first) - ln + 1):
                run = first[i:i + ln]
                if all(any(t[j:j + ln] == run for j in range(len(t) - ln + 1)) for t in low[1:]):
                    hit = names[0][spans[0][i][0]:spans[0][i + ln - 1][1]]
                    break
            if hit and re.search(r"[A-Za-z]{3,}", hit):
                if len(hit) > len(best):
                    best = hit
                break
    return best.strip(" ,:'")


def kind_of(card):
    cid, labels = card["id"], card.get("cardLabels") or []
    if FS_RE.match(cid):
        return "focusSpell"
    if SK_RE.match(cid):
        return "summon" if card.get("isSummonCard") else "unit"
    if cid.startswith("M_MD_"):
        return "megaMod"
    if cid.startswith("MD_"):
        return "module"
    if cid.startswith("PA_"):
        return "paragon"
    if cid.startswith("GD_"):
        return "guardian"
    if cid.startswith("Trap_"):
        return "trap"
    if "TreasureChest" in labels or cid.startswith("TC_"):
        return "treasure"
    if cid.endswith("doggo"):
        return "summon"
    return "spell"  # keyword spells, brews, offering, recall, relic-granted spells, ...


def main():
    he = raw("He")
    ao = raw("ao")
    ml = raw("Ml")
    packs = raw("BS")
    planner = json.loads((CACHE / "planner_data.json").read_text(encoding="utf-8"))
    bundle = (CACHE / "wiki_bundle.js").read_text(encoding="utf-8")

    # ---- dealer mapping: official literal in the bundle, cross-checked against races ----
    m = re.search(r"\{thunk:\"SK_1\"[^}]*\}", bundle)
    if not m:
        sys.exit("route->SK mapping literal not found in wiki bundle")
    route_to_sk = dict(re.findall(r"(\w+):\"(SK_\d+)\"", m.group(0)))
    sk_to_route = {v: k for k, v in route_to_sk.items()}
    route_race = {d["routeName"]: d["races"] for d in ml}
    route_name = {d["routeName"]: d["dealerName"] for d in ml}
    race_to_route = {r: d["routeName"] for d in ml for r in d["races"]}
    issues = []
    if set(route_to_sk) != set(route_race):
        issues.append(f"bundle mapping routes {sorted(route_to_sk)} != Ml routes {sorted(route_race)}")
    if set(ao) != set(sk_to_route):
        issues.append(f"ao keys {sorted(ao)} != mapped SK keys {sorted(sk_to_route)}")

    # pool membership
    pool = {}
    for sk, block in ao.items():
        if block.get("total_cards") != len(block["cards"]):
            issues.append(f"ao {sk}: total_cards {block.get('total_cards')} != len(cards) {len(block['cards'])}")
        for cid in block["cards"]:
            pool[cid] = sk

    pack_of = defaultdict(list)
    for p in packs:
        for cid in p["cardIds"]:
            pack_of[cid].append(p["packName"])

    # ---- planner join tables ----
    pcards = {c["id"]: c for c in planner["cards"]}
    bookmap = planner["bookmap"]["cards"]
    planner_dealer_to_route = {}
    for d in ml:
        planner_dealer_to_route[d["dealerName"].replace(" ", "")] = d["routeName"]
    by_name = defaultdict(list)
    for c in planner["cards"]:
        by_name[(norm(c["name"]), planner_dealer_to_route.get(c["dealer"]))].append(c)

    # ---- manifest ----
    manifest = None
    if MANIFEST.exists():
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8")).get("images", {})

    def img(*keys):
        """First of `keys` that exists. Card art lives under cards/<id>; modules, treasures and
        spells that the wiki serves from modules/, spells/ or treasures/ were saved as items/<id>."""
        if manifest is not None:
            for key in keys:
                rel = manifest.get(key)
                if rel:
                    return "/img/" + rel.replace("\\", "/")
            return None
        for key in keys:  # no manifest yet: fall back to what is on disk, else the convention path
            if (IMG_DIR / f"{key}.webp").exists():
                return f"/img/{key}.webp"
        return f"/img/{keys[0]}.webp"

    he_ids = {c["id"] for c in he}
    units, skipped = [], []
    join_stats = Counter()
    dealer_mismatch = []
    for c in he:
        cid = c["id"]
        name = c.get("originalName")
        if not name or name == "undefined":
            skipped.append(cid)
            continue
        kind = kind_of(c)
        msk = SK_RE.match(cid)
        mfs = FS_RE.match(cid)
        family = version = None
        dealer = None
        dealer_source = None
        race = c.get("raceType")
        if msk:
            family = f"SK_{msk.group(1)}_{msk.group(2)}"
            version = int(msk.group(3))
            dealer = sk_to_route.get(f"SK_{msk.group(1)}")
            dealer_source = "id"
            if dealer is None:
                issues.append(f"{cid}: SK_{msk.group(1)} has no dealer route in the wiki mapping")
            elif race not in route_race[dealer]:
                dealer_mismatch.append((cid, dealer, race))
        elif mfs:
            parent = mfs.group(1)
            dealer = sk_to_route.get("SK_" + parent.split("_")[1])
            dealer_source = "id"
        elif race and race != "Neutral" and race in race_to_route:
            dealer = race_to_route[race]
            dealer_source = "race"
        if pool.get(cid) and dealer and pool[cid] != route_to_sk[dealer]:
            dealer_mismatch.append((cid, dealer, "listed under " + pool[cid]))

        ld = (c.get("levelData") or [None])[0] or {}

        # planner join: bookmap -> exact name+dealer (unique) -> normalised name+dealer (unique)
        pc, how = None, None
        if cid in bookmap and bookmap[cid] in pcards:
            pc, how = pcards[bookmap[cid]], "bookmap"
        elif dealer and kind in ("unit", "summon"):
            exact = [x for x in planner["cards"]
                     if x["name"] == name and planner_dealer_to_route.get(x["dealer"]) == dealer]
            if len(exact) == 1:
                pc, how = exact[0], "name"
            else:
                cands = by_name.get((norm(name), dealer), [])
                if len(cands) == 1:
                    pc, how = cands[0], "name-normalised"
        if pc is not None:
            # sanity: planner record must agree with the official one
            if norm(pc["name"]) != norm(name):
                issues.append(f"{cid}: planner name {pc['name']!r} != wiki {name!r} ({how})")
            if pc.get("rarity") and c.get("rarity") and pc["rarity"].lower() != c["rarity"].lower():
                issues.append(f"{cid}: planner rarity {pc['rarity']} != wiki {c['rarity']} ({how})")
        join_stats[how or "none"] += 1

        fs_id = cid + "_FS"
        start = c.get("startTime")
        rec = {
            "id": cid,
            "name": name,
            "slug": c.get("name"),
            "kind": kind,
            "family": family,
            "version": version,
            "dealer": dealer,
            "dealerName": route_name.get(dealer) if dealer else None,
            "dealerSource": dealer_source,
            "race": race,
            "tier": c.get("tier"),
            "rarity": title_rarity(c.get("rarity")),
            "attack": ld.get("attack"),
            "health": ld.get("defend"),
            "goldenAttack": ld.get("attack_Gold"),
            "goldenHealth": ld.get("defend_Gold"),
            "keywords": list(c.get("cardKeyWords") or []),
            "labels": list(c.get("cardLabels") or []),
            "categories": list(c.get("categories") or []),
            "upgradeAbility": bool(c.get("upgradeAbility")),
            "isSummon": bool(c.get("isSummonCard")),
            "releasedAt": (datetime.datetime.fromtimestamp(start, datetime.timezone.utc).date().isoformat()
                           if isinstance(start, (int, float)) else None),
            "packs": pack_of.get(cid, []),
            "parentUnit": mfs.group(1) if mfs else None,
            "focusSpell": fs_id if fs_id in he_ids else None,
            "associated": [a for a in (c.get("associateCardId") or []) if not a.endswith("_Gold")],
            "effect": (pc.get("effect") or None) if pc else None,
            "goldenEffect": (pc.get("gold") or None) if pc else None,
            "effectSource": how,
            "communityTier": (pc.get("tier") or None) if pc else None,
            "plannerId": pc["id"] if pc else None,
            "inPool": cid in pool,
            "image": img(f"cards/{cid}", f"items/{cid}"),
            "goldenImage": img(f"cards/{cid}_Gold", f"items/{cid}_Gold"),
        }
        units.append(rec)

    def sort_key(u):
        m2 = SK_RE.match(u["id"])
        if m2:
            return (0, int(m2.group(1)), int(m2.group(2)), int(m2.group(3)), u["id"])
        return (1, u["kind"], 0, 0, u["id"])

    units.sort(key=sort_key)

    # ---- families ----
    fams = defaultdict(list)
    for u in units:
        if u["family"] and u["kind"] in ("unit", "summon"):
            fams[u["family"]].append(u)
    families = []
    for fam, vs in fams.items():
        vs.sort(key=lambda u: u["version"])
        names = [u["name"] for u in vs]
        # base name = longest contiguous word run shared by every version name
        common = common_run(names)
        community = None
        for u in vs:
            if u["plannerId"] is not None:
                community = pcards[u["plannerId"]].get("famName")
                break
        in_all = bool(community) and all(norm(community) in norm(n) for n in names)
        if in_all and len(community) >= len(common):
            base, source = community, "planner-famName (in every version name)"
        elif common and community and norm(common) in norm(community) and norm(community) in norm(names[0]):
            # planner name is a more specific form of the shared words and is the base card's name
            base, source = community, "planner-famName (extends wiki common words)"
        elif common:
            base, source = common, "wiki-common-words"
        elif community:
            base, source = community, "planner-famName"
        else:
            base, source = names[0], "wiki-version-1"
        tiers = sorted({u["tier"] for u in vs})
        if len(tiers) != 1:
            issues.append(f"family {fam} has mixed tiers {tiers}")
        dealer, fno = vs[0]["dealer"], int(fam.split("_")[2])
        families.append({
            "family": fam,
            "dealer": dealer,
            "slot": fno,
            "name": base,
            "nameSource": source,
            "communityName": community,
            "tier": tiers[0] if len(tiers) == 1 else None,
            "race": vs[0]["race"],
            "isToken": all(u["kind"] == "summon" for u in vs),
            "inPool": any(u["inPool"] for u in vs),
            "attack": vs[0]["attack"],
            "health": vs[0]["health"],
            "rarities": sorted({u["rarity"] for u in vs if u["rarity"]},
                               key=["Common", "Rare", "Epic", "Legendary"].index),
            "versions": [u["id"] for u in vs],
        })
    families.sort(key=lambda f: (int(f["family"].split("_")[1]), f["slot"]))
    # base names must be unique per dealer: fall back to the community name, then the v1 name
    seen = Counter((f["dealer"], norm(f["name"])) for f in families)
    for f in families:
        if seen[(f["dealer"], norm(f["name"]))] > 1:
            alt = f["communityName"] if f["communityName"] and norm(f["communityName"]) != norm(f["name"]) else None
            if alt:
                f["name"], f["nameSource"] = alt, "planner-famName (disambiguation)"
    dup = [k for k, v in Counter((f["dealer"], norm(f["name"])) for f in families).items() if v > 1]
    if dup:
        issues.append(f"duplicate family base names within a dealer: {dup}")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "units.json").write_text(json.dumps(units, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (OUT / "unit_families.json").write_text(json.dumps(families, indent=1, ensure_ascii=False) + "\n",
                                            encoding="utf-8")

    # ---- validation / report ----
    ids = [u["id"] for u in units]
    assert len(ids) == len(set(ids)), "duplicate ids"
    assert len(units) + len(skipped) == len(he), "record count drift"
    missing_packs = sorted({c for p in packs for c in p["cardIds"]} - set(ids))
    if missing_packs:
        issues.append(f"pack card ids not emitted: {missing_packs}")
    missing_pool = sorted(set(pool) - set(ids))
    if missing_pool:
        issues.append(f"pool ids not emitted: {missing_pool}")
    for u in units:
        if u["kind"] in ("unit",) and (u["attack"] is None or u["rarity"] is None or u["dealer"] is None):
            issues.append(f"{u['id']}: shop unit missing attack/rarity/dealer")
    kinds = Counter(u["kind"] for u in units)
    shop = [u for u in units if u["kind"] == "unit"]
    pool_units = [u for u in units if u["inPool"]]
    print(f"units.json: {len(units)} records ({dict(kinds)}); skipped placeholder records: {skipped}")
    print(f"inPool: {len(pool_units)} / ao pool {len(pool)}")
    print(f"effect join: {dict(join_stats)}")
    print(f"  shop units with effect: {sum(1 for u in shop if u['effect'])}/{len(shop)}; "
          f"pool cards with effect: {sum(1 for u in pool_units if u['effect'])}/{len(pool_units)}; "
          f"with goldenEffect: {sum(1 for u in units if u['goldenEffect'])}")
    print(f"  pool cards without effect: {[u['id'] for u in pool_units if not u['effect']]}")
    print(f"unit_families.json: {len(families)} families "
          f"({sum(1 for f in families if not f['isToken'])} shop, {sum(1 for f in families if f['isToken'])} token); "
          f"nameSource {dict(Counter(f['nameSource'] for f in families))}")
    per_dealer = Counter(f["dealer"] for f in families if not f["isToken"] and f["slot"] <= 20)
    print(f"shop families (slot<=20) per dealer: {dict(per_dealer)}")
    print(f"dealer mismatches: {dealer_mismatch or 'none'}")
    if manifest is None:
        miss = [u["id"] for u in units if not (ROOT / "public" / u["image"].lstrip("/")).exists()]
        miss_g = [u["id"] for u in units if not (ROOT / "public" / u["goldenImage"].lstrip("/")).exists()]
        print(f"images: manifest absent -> paths kept unverified; missing on disk: "
              f"{len(miss)} normal {miss[:40]}, {len(miss_g)} golden {miss_g[:40]}")
    else:
        miss = [u["id"] for u in units if not u["image"]]
        miss_g = [u["id"] for u in units if not u["goldenImage"]]
        print(f"images (manifest): normal {len(units) - len(miss)}/{len(units)} missing {miss}; "
              f"golden {len(units) - len(miss_g)}/{len(units)} missing {miss_g}")
    print("issues:", *(issues or ["none"]), sep="\n  ")


if __name__ == "__main__":
    main()
