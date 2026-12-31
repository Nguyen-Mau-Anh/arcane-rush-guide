"""Validate combo and matchup analysis files against the game data.

Checks src/data/combos/<route>.json and src/data/matchups/<route>.json:
  - required fields and allowed values (category, rating, score range, opponents are real dealers)
  - every piece / name resolves EXACTLY to the data (unit, hero, relic, spell, item, keyword)
  - unit pieces belong to this dealer or the neutral dealer (cross-faction combos may use their partner dealers)
  - hero and relic pieces belong to this dealer (heroes/relics are dealer-specific)
  - loadouts pick at most one version per unit family, only from this dealer
Usage: python3 -I tools/check_combos.py [route ...]     exit 1 on any error
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "src" / "data"


def load(name, key):
    d = json.loads((DATA / f"{name}.json").read_text())
    return d.get(key, []) if isinstance(d, dict) else d


units = load("units", "units")
heroes = load("heroes", "heroes")
relics = load("relics", "relics")
spells = load("spells", "spells")
items = load("items", "items")
keywords = load("keywords", "keywords")
dealers = load("dealers", "dealers")
ROUTES = {d["route"] for d in dealers}
NEUTRAL = next((d["route"] for d in dealers if d.get("neutral")), "jingle_jack")
unit_by_name = {}
for u in units:
    unit_by_name.setdefault(u["name"], []).append(u)
# Names are not unique (two "Astrid" heroes, 34 relic names shared by a legacy and a dealer-exclusive relic).
# The site resolves a name to the FIRST record, so keep first-wins here too; a piece may pin a record with "id".
hero_by_name, relic_by_name = {}, {}
for h in heroes:
    hero_by_name.setdefault(h["name"], h)
for r in relics:
    relic_by_name.setdefault(r["name"], r)
hero_by_id = {h["id"]: h for h in heroes}
relic_by_id = {r["id"]: r for r in relics}
spell_names = {s["name"] for s in spells}
item_names = {i["name"] for i in items}
kw_names = {k["name"].lower() for k in keywords}
CATS = {"engine", "pair", "hero", "relic", "spell", "economy", "golden", "neutral", "cross-faction"}
RATINGS = {"S", "A", "B", "C"}


def named(t, s):
    """Plan lists hold plain names; "Name#Id" pins one record when the name is shared."""
    n, _, i = str(s).partition("#")
    return {"type": t, "name": n, **({"id": i} if i else {})}


SHARED = {}
for _t, _rows in (("hero", heroes), ("relic", relics), ("spell", spells)):
    _c = {}
    for _r in _rows:
        _c.setdefault(_r["name"], []).append(_r)
    SHARED[_t] = {k: v for k, v in _c.items() if len(v) > 1}


def check_piece(p, route, allowed_dealers, where, errs):
    t, n = p.get("type"), p.get("name")
    if t in SHARED and n in SHARED[t] and not p.get("id"):
        opts = ", ".join(f"{r['id']} ({(next((l.get('text') for l in r.get('levels', []) if l.get('text')), None) or r.get('text') or r.get('abilityText') or '')[:50]!r})"
                         for r in SHARED[t][n])
        errs.append(f'{where}: {t} {n!r} is a shared name; the site would show the first record. Pin it with "id" '
                    f'(or write "{n}#<id>" in a plan list), one of {opts}')
        return
    if t in ("keyword", "kw"):
        if str(n).lower() not in kw_names:
            errs.append(f"{where}: unknown keyword {n!r}")
        return
    if t == "unit":
        us = unit_by_name.get(n)
        if not us:
            errs.append(f"{where}: unknown unit {n!r}")
        elif not any(u.get("dealer") in allowed_dealers for u in us):
            errs.append(f"{where}: unit {n!r} belongs to {sorted({u.get('dealer') for u in us})}, not {sorted(allowed_dealers)}")
    elif t == "hero":
        h = hero_by_id.get(p.get("id")) if p.get("id") else hero_by_name.get(n)
        if p.get("id") and (not h or h["name"] != n):
            errs.append(f"{where}: hero id {p.get('id')!r} is not {n!r}")
            return
        if not h:
            errs.append(f"{where}: unknown hero {n!r}")
        elif h.get("dealer") not in allowed_dealers:
            alt = [x["id"] for x in heroes if x["name"] == n and x.get("dealer") in allowed_dealers]
            errs.append(f"{where}: hero {n!r} belongs to {h.get('dealer')}" + (f' (name is shared; add "id": "{alt[0]}")' if alt else ""))
    elif t == "relic":
        r = relic_by_id.get(p.get("id")) if p.get("id") else relic_by_name.get(n)
        if p.get("id") and (not r or r["name"] != n):
            errs.append(f"{where}: relic id {p.get('id')!r} is not {n!r}")
            return
        if not r:
            errs.append(f"{where}: unknown relic {n!r}")
        elif r.get("dealer") not in allowed_dealers:
            alt = [x["id"] for x in relics if x["name"] == n and x.get("dealer") in allowed_dealers]
            errs.append(f"{where}: relic {n!r} belongs to {r.get('dealer')}" + (f' (name is shared; add "id": "{alt[0]}")' if alt else ""))
    elif t == "spell":
        if n not in spell_names:
            errs.append(f"{where}: unknown spell {n!r}")
    elif t == "item":
        if n not in item_names and n not in spell_names:
            errs.append(f"{where}: unknown item {n!r}")
    else:
        errs.append(f"{where}: bad piece type {t!r}")


def check_same_slot(pieces, where, errs):
    """You equip ONE card version per unit slot (family), so a combo can't need two versions of the same slot on the
    board at once. A piece marked "alternative": true is an either/or option and is exempt."""
    seen = {}
    for pc in pieces:
        if pc.get("type") != "unit" or pc.get("alternative"):
            continue
        fams = {u.get("family") for u in unit_by_name.get(pc.get("name"), []) if u.get("family")}
        for fam in fams:
            if fam in seen and seen[fam] != pc["name"]:
                errs.append(f"{where}: {pc['name']!r} and {seen[fam]!r} are versions of the same unit slot ({fam}) and can't "
                            f"both be equipped — keep one, or mark the other \"alternative\": true if either works")
            seen.setdefault(fam, pc["name"])


def check_combos(route):
    errs = []
    p = DATA / "combos" / f"{route}.json"
    if not p.exists():
        return [f"{p.relative_to(ROOT)} missing"]
    d = json.loads(p.read_text())
    if d.get("dealer") != route:
        errs.append(f"combos/{route}: dealer field is {d.get('dealer')!r}")
    own = {route, NEUTRAL}
    ids = set()
    for i, c in enumerate(d.get("combos", [])):
        w = f"combos/{route}[{c.get('id', i)}]"
        for f in ("id", "name", "category", "rating", "pieces", "howItWorks"):
            if not c.get(f):
                errs.append(f"{w}: missing {f}")
        if c.get("id") in ids:
            errs.append(f"{w}: duplicate id")
        ids.add(c.get("id"))
        if c.get("category") not in CATS:
            errs.append(f"{w}: bad category {c.get('category')!r}")
        if c.get("rating") not in RATINGS:
            errs.append(f"{w}: bad rating {c.get('rating')!r}")
        allowed = own | set(c.get("partners") or []) if c.get("category") == "cross-faction" else own
        for pc in c.get("pieces", []):
            check_piece(pc, route, allowed, w, errs)
        check_same_slot(c.get("pieces", []), w, errs)
    for t in d.get("triggers", []):
        for n in t.get("enablers", []) + t.get("payoffs", []):
            if n not in unit_by_name and n not in hero_by_name and n not in relic_by_name and n not in spell_names:
                errs.append(f"combos/{route} trigger {t.get('trigger')}: unknown name {n!r}")
    for g in d.get("goldenPriorities", []):
        if g.get("name") not in unit_by_name:
            errs.append(f"combos/{route} goldenPriorities: unknown unit {g.get('name')!r}")
    for n in (d.get("economy") or {}).get("bestCoinCards", []):
        if n not in unit_by_name and n not in spell_names:
            errs.append(f"combos/{route} economy.bestCoinCards: unknown {n!r}")
    for gp in d.get("gamePlans", []):
        w = f"combos/{route} plan {gp.get('name')!r}"
        for n in gp.get("keyPieces", []):
            check_piece(named("unit", n), route, own, w, errs)
        for n in gp.get("heroes", []):
            check_piece(named("hero", n), route, {route}, w, errs)
        for n in gp.get("relics", []):
            check_piece(named("relic", n), route, {route}, w, errs)
        fams = {}
        for pick in gp.get("loadout", []):
            n = pick.get("card") if isinstance(pick, dict) else pick
            us = [u for u in unit_by_name.get(n, []) if u.get("dealer") == route]
            if not us:
                errs.append(f"{w} loadout: {n!r} is not a {route} unit")
                continue
            fam = us[0].get("family")
            if fam in fams:
                errs.append(f"{w} loadout: {n!r} and {fams[fam]!r} are versions of the same unit slot ({fam}) — pick one")
            fams[fam] = n
        errs += check_board(gp, route, w)
    return errs


def check_board(gp, route, w):
    """Final board: six seats, each a real card from the loadout (or a neutral) or an `open` note, one per unit slot."""
    board = gp.get("board")
    if not board:
        return [f"{w}: missing final board"]
    errs = [] if len(board) == 6 else [f"{w} board: {len(board)} seats, expected 6"]
    loadout = {p.get("card") if isinstance(p, dict) else p for p in gp.get("loadout", [])}
    fams = {}
    for seat in board:
        n = seat.get("card")
        if not n:
            if not seat.get("open"):
                errs.append(f"{w} board: a seat has neither 'card' nor 'open'")
            continue
        us = [u for u in unit_by_name.get(n, []) if u.get("dealer") in (route, NEUTRAL) and u.get("inPool")]
        if not us:
            errs.append(f"{w} board: {n!r} is not a {route} or neutral card in the current pool")
            continue
        if us[0].get("dealer") == route and n not in loadout:
            errs.append(f"{w} board: {n!r} is not in this plan's loadout")
        fam = us[0].get("family")
        if fam in fams:
            errs.append(f"{w} board: {n!r} and {fams[fam]!r} are versions of the same unit slot ({fam})")
        fams[fam] = n
    return errs


def check_matchups(route):
    errs = []
    p = DATA / "matchups" / f"{route}.json"
    if not p.exists():
        return []  # optional until the matchup stage runs
    d = json.loads(p.read_text())
    opp = set()
    for m in d.get("vs", []):
        o = m.get("opponent")
        if o not in ROUTES or o == route:
            errs.append(f"matchups/{route}: bad opponent {o!r}")
        if not isinstance(m.get("score"), int) or not -2 <= m["score"] <= 2:
            errs.append(f"matchups/{route} vs {o}: score must be an int -2..2")
        if not m.get("why"):
            errs.append(f"matchups/{route} vs {o}: missing why")
        opp.add(o)
    missing = ROUTES - {route} - opp
    if d.get("vs") and missing:
        errs.append(f"matchups/{route}: missing opponents {sorted(missing)}")
    for pr in d.get("pairings", []):
        if pr.get("partner") not in ROUTES:
            errs.append(f"matchups/{route}: bad partner {pr.get('partner')!r}")
        for cc in pr.get("crossCombos", []):
            check_same_slot(cc.get("pieces", []), f"matchups/{route} pairing {pr.get('partner')} {cc.get('name')!r}", errs)
            for pc in cc.get("pieces", []):
                check_piece(pc, route, {route, NEUTRAL, pr.get("partner")}, f"matchups/{route} pairing {pr.get('partner')}", errs)
    return errs


routes = sys.argv[1:] or sorted(ROUTES)
all_errs = []
for r in routes:
    all_errs += check_combos(r) + check_matchups(r)
for e in all_errs:
    print(e)
print(f"{len(routes)} dealer(s) checked, {len(all_errs)} problem(s).")
sys.exit(1 if all_errs else 0)
