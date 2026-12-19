"""Build the core datasets of the fan guide: dealers, keywords, rules, official guides, packs, videos, links.

Usage (from anywhere):  python3 -I tools/build/core.py

Reads only:
  tools/.cache/wiki_raw/*.json   (static data blocks of the OFFICIAL wiki bundle)
  tools/.cache/wiki_bundle.js    (the official wiki bundle, for JSX text + route->SK map)
  tools/.cache/planner_data.json (community fan tool https://arcanerushed.app)
  public/img/_manifest.json      (optional; image availability)
Writes:
  src/data/{dealers,keywords,rules,guides_official,packs,videos,links}.json

Idempotent: output depends only on the inputs above (no clocks, no network).
Official data always wins. Community prose is never copied: the dealer summaries and
community rule notes below were written for this project and only cite their source.
"""
from __future__ import annotations

import glob
import html
import json
import re
import sys
from collections import Counter, OrderedDict, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "tools" / ".cache"
RAW = CACHE / "wiki_raw"
OUT = ROOT / "src" / "data"
IMG_DIR = ROOT / "public" / "img"
MANIFEST = IMG_DIR / "_manifest.json"

WIKI = "https://wiki.arcanerush.geargames.com"
PLANNER = "https://arcanerushed.app"

WARN: list[str] = []


def warn(msg: str) -> None:
    WARN.append(msg)


def L(suffix: str):
    files = sorted(glob.glob(str(RAW / f"*_{suffix}.json")))
    if not files:
        sys.exit(f"missing wiki block *_{suffix}.json")
    return json.loads(Path(files[0]).read_text(encoding="utf-8"))


He, JK, QK, T4 = L("He"), L("JK"), L("QK"), L("T4")
tC, D4, K4, AO, ML = L("tC"), L("D4"), L("K4"), L("ao"), L("Ml")
OR, BS, OK_VIDEOS = L("Or"), L("BS"), L("Ok")
FAQ, CLANWAR, BEGINNER, CONDUCT = L("cC"), L("Yk"), L("Bk"), L("U4")
GUIDE_INDEX, NAV, SOCIAL = L("xk"), L("J1"), L("$k")
BUNDLE = (CACHE / "wiki_bundle.js").read_text(encoding="utf-8")
PLAN = json.loads((CACHE / "planner_data.json").read_text(encoding="utf-8"))

HE = {c["id"]: c for c in He}
T4I = {t["id"]: t for t in T4}
TCI = {t["id"]: t for t in tC}
QKI = {q["id"]: q for q in QK}

# ---------------------------------------------------------------- images
_manifest = None
if MANIFEST.exists():
    try:
        _manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except Exception:  # half-written while the downloader runs
        _manifest = None
MANIFEST_KEYS = set((_manifest or {}).get("images", {}).keys()) if _manifest else None
IMG_STATS = Counter()
IMG_MISSING: list[str] = []


def img(key: str | None) -> str | None:
    """Manifest key (e.g. 'cards/SK_1_1_1') -> web path '/img/<key>.webp'.

    With a manifest: only keys it lists are returned (others -> None, recorded).
    Without one: the conventional path is returned and counted as unverified.
    """
    if not key:
        return None
    if MANIFEST_KEYS is not None:
        if key in MANIFEST_KEYS:
            IMG_STATS["ok"] += 1
            return f"/img/{key}.webp"
        IMG_STATS["missing"] += 1
        IMG_MISSING.append(key)
        return None
    IMG_STATS["unverified"] += 1
    if not (IMG_DIR / f"{key}.webp").exists():
        IMG_STATS["not_on_disk_yet"] += 1
    return f"/img/{key}.webp"


def asset_key(path: str | None) -> str | None:
    """'/assets/img/guide/basic.jpg' -> 'guide/basic' (same rule as tools/download_images.py)."""
    if not path:
        return None
    p = path.strip()
    if p.startswith("./"):
        p = p[1:]
    if not p.startswith("/assets/img/"):
        return None
    return p.replace("/assets/img/", "").rsplit(".", 1)[0]


def entity_key(ref: str) -> str | None:
    """Resolve an id or file name used by the wiki (card id, T4 id, treasure file, asset path)."""
    if ref.startswith("/assets/img/"):
        return asset_key(ref)
    rid = ref.rsplit(".", 1)[0] if ref.lower().endswith((".png", ".jpg", ".webp")) else ref
    if rid in HE:
        return f"cards/{rid}"
    if rid in T4I or (rid.endswith("_Gold") and rid[:-5] in T4I):
        return f"items/{rid}"
    if rid.endswith("_Gold") and rid[:-5] in HE:
        return f"cards/{rid}"
    warn(f"unresolved image reference {ref!r}")
    return None


# ---------------------------------------------------------------- text helpers
def clean_html(s: str) -> str:
    """Official wiki strings carry light HTML. Convert to plain text with **bold** and list markers."""
    raw = s
    bullet = "small-dot" in raw
    lead = re.match(r"^\s*((?:&nbsp;?|\s)*)", raw).group(1)
    indent_nbsp = len(re.findall(r"&nbsp;?", lead))
    s = re.sub(r"<div><i class=\"fas fa-circle small-dot\"></i></div>", " ", s)
    s = re.sub(r"&nbsp;?", " ", s)
    s = re.sub(r"<b>\s*(.*?)\s*</b>", r" **\1** ", s, flags=re.S)
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([.,;:!?)])", r"\1", s)
    s = s.replace("( ", "(")
    if not s:
        return ""
    if bullet:
        return "- " + s
    if indent_nbsp >= 8 and not re.match(r"^\d+\.", s):
        return "   " + s  # continuation of the numbered item above
    return s


def strip_md(s: str) -> str:
    return s.replace("**", "").lstrip("- ").strip()


def slugify(s: str) -> str:
    s = re.sub(r"\(.*?\)", "", s).strip().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def iso(ts: int) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def dump(name: str, data) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ================================================================= DEALERS
# The official wiki's own route -> shopkeeper map (variable `ck` in the bundle).
m = re.search(r"\{thunk:\"SK_1\"[^}]*\}", BUNDLE)
ROUTE_TO_SK = dict(re.findall(r"(\w+):\"(SK_\d+)\"", m.group(0))) if m else {}
if not ROUTE_TO_SK:
    warn("route->SK map not found in bundle; falling back to raceType inference only")

# Independent check: dominant raceType of every SK_<n>_* unit.
race_by_sk: dict[str, Counter] = defaultdict(Counter)
for c in He:
    mm = re.match(r"^(SK_\d+)_", c["id"])
    if mm:
        race_by_sk[mm.group(1)][c.get("raceType")] += 1
SK_RACE = {sk: cnt.most_common(1)[0][0] for sk, cnt in race_by_sk.items()}
RACE_TO_SK = {r: sk for sk, r in SK_RACE.items()}

RARITY_ORDER = {"BASIC": 0, "COMMON": 1, "RARE": 2, "EPIC": 3, "LEGENDARY": 4, "ANCIENT": 5}


def family_of(uid: str) -> str:
    return uid.rsplit("_", 1)[0]


# Community dealer summaries: ORIGINAL wording written for this guide, informed by the strategy
# notes of the arcanerushed.app planner (source cited per dealer). Card names are game facts and
# are checked against the official data below (unknown names are reported as warnings).
COMMUNITY = {
    "thunk": dict(
        identity="An aggressive attack-trigger faction: Orcs get stronger each time one of them swings, and ally deaths feed Avenge payoffs.",
        winCondition="Hand out Rage and Multistrike early (Uruk Captain), let board-wide attack engines such as Tyrranical Tul'Rag and Chillin' Orclops snowball, then finish with self-scaling attackers like Raging Axer.",
        positioning=[
            "Fill all six slots: the side with more units attacks first, and per-Orc buffs scale with board size.",
            "Seat 'whenever an Orc attacks' engines in the first slots so their buffs land before the rest of the line attacks.",
            "Avenge attackers such as Twinfang Alpha belong late in the order, after ally deaths have piled up.",
            "Rage and Taunt bodies hold the front row and protect the back.",
            "In death-payoff boards, a unit like Trophy-Toasting Grimsnout should die early: Taunt helps it, Rage works against it.",
        ],
        mentions=["Uruk Captain", "Tyrranical Tul'Rag", "Chillin' Orclops", "Raging Axer", "Twinfang Alpha", "Trophy-Toasting Grimsnout"],
    ),
    "roni": dict(
        identity="A Combo engine: an Elf with Combo fires whenever you play a card, from any faction, whose Tier is equal to or higher than its own.",
        winCondition="Play the low-Tier Combo Elves first, then follow with higher-Tier cards to fire several Combos in one turn; permanent scalers such as Faelan Twinspell and the Archivists, plus the Caedrel bounce effects, keep the chain going.",
        positioning=[
            "Combo cares about the order you play cards in the Recruit Phase, not about board slots.",
            "Keep Ranged damage dealers in the back row, where they are shielded and never take damage back.",
            "Barrier and Taunt Elves in the front row soak the opening hits.",
            "End Turn buffers such as Archmage Caedrel and Recurring Archivist go early in the 1-6 order.",
        ],
        mentions=["Faelan Twinspell", "Archmage Caedrel", "Recurring Archivist"],
    ),
    "jingle_jack": dict(
        identity="The Neutral dealer: his units join every run next to your three faction dealers, and many of his payoffs reward boards that mix several factions.",
        winCondition="Field as many different factions as you can for Sovereign Shakka, double Death triggers with Double-Trouble Bjorn, and let Shay Everlight spread keywords to the team when it dies.",
        positioning=[
            "Double-Trouble Bjorn must survive while others die, so keep it in the back.",
            "Keyword-spreading Death units such as Shay Everlight work best up front, where they die early.",
            "Sovereign Shakka buffs at End Turn; protect it in the back so it keeps firing.",
        ],
        mentions=["Sovereign Shakka", "Double-Trouble Bjorn", "Shay Everlight"],
    ),
    "barmund": dict(
        identity="A Brew faction: playing Brews sets off Cheers payoffs, so the board grows every turn behind a wall of Taunt units.",
        winCondition="Two routes. Cheers: Brew-Mammy Boima passes Brews along, Whirling Gunnar adds more, and Cheerer's Union and Dromlim Smash cash in each Cheers. Hand Brews: Toastmaster Thorim doubles Brews played from hand, Big-Spender Boima refills the hand, and Union Benefactor pays off every Brew.",
        positioning=[
            "End Turn effects resolve in slot order; seat a Dromlim Smash on Brew-Mammy Boima's left so the Brews she passes reach it.",
            "Taunt tanks such as the Vaultkeepers hold the front row while the brewed carries grow behind them.",
            "Board-wide End Turn buffs reward a full six-unit board.",
        ],
        mentions=["Brew-Mammy Boima", "Whirling Gunnar", "Cheerer's Union", "Dromlim Smash", "Toastmaster Thorim", "Big-Spender Boima", "Union Benefactor"],
    ),
    "gorm": dict(
        identity="A Frostbite control faction: a Frostbitten enemy deals no damage until it attacks or takes damage, and Nords profit from every Frostbite applied.",
        winCondition="Apply several Frostbites each turn, then attack with Nords whose Warcry payoffs (Glacial Gains) scale with the Frostbites applied that turn; Avenge Yetis grow from allied deaths.",
        positioning=[
            "Frostbite sources go early in the order so the payoffs can count them.",
            "Yeti Chonker variants with Taunt hold the front row.",
            "Avenge Yetis sit later in the order so deaths accumulate first.",
        ],
        mentions=["Glacial Gains", "Protective Yeti Chonker"],
    ),
    "saya": dict(
        identity="A hand-based faction: Ambush units enter mid-combat and scale with the units waiting in your hand, while Stealth and Revive keep key attackers alive.",
        winCondition="Hold a hand of high-DMG units so Kunoichi Twinblade's Ambush converts it into damage, with Revive giving it a second entry; buffing cards in hand raises every Ambush payoff.",
        positioning=[
            "Ambush units deploy from reserve, so a full hand of strong units matters more than exact slots.",
            "Stealth carries are safest in the back until they strike.",
            "One durable front-liner buys time for the Ambush entries.",
            "The Kabu summoners pull your highest-DMG Ninja from hand, so make sure that unit is your carry.",
        ],
        mentions=["Kunoichi Twinblade", "Kabuboss"],
    ),
    "tuck": dict(
        identity="A Treasure economy: Pirates open Treasures and collect Bounty drops from slain enemies to advance Plunder, which pays out across the board.",
        winCondition="Mark enemies with Bounty, open Treasures and trigger Plunder repeatedly; Admiral Booty Bill turns every Plunder into permanent stats for the whole team.",
        positioning=[
            "Board-wide Plunder rewards favour a full six-unit board.",
            "Taunt in front; Ranged Pirates in the back.",
            "Keep the Plunder engine alive in the back so it keeps stacking.",
            "Exception: a Bodacious Booty carrying Treasure Death effects is meant to die, so give it Taunt.",
        ],
        mentions=["Admiral Booty Bill", "Bodacious Booty"],
    ),
    "brimlet": dict(
        identity="A discard faction: throwing cards away triggers Discarded effects that buff Demons in hand and on board, and Fading cards discard themselves.",
        winCondition="Loop discards to inflate your Demons, then fetch high-Tier Demons with Balrock the Fallen so each cycle summons a bigger board.",
        positioning=[
            "Go wide with your discard-buffed Demons.",
            "A sturdy Demon up front shields the pumped carries.",
            "Protect summon engines such as Balrock the Fallen so each cycle refills bigger.",
        ],
        mentions=["Balrock the Fallen"],
    ),
    "mimi": dict(
        identity="Link and Modules: Linked Gnomes share incoming damage and stat gains, Augment bolts Modules onto Gnomes, and Death summons refill the line.",
        winCondition="Link as many Gnomes as possible so buffs spread across the board; Botsitter Gamba buffs Gnomes and leaves more Linked bodies when it dies.",
        positioning=[
            "A sturdy Linked Gnome in front soaks hits, because damage is split across the Link.",
            "Spread Linked units so the chain survives losses.",
            "Keep Death-summon engines such as Botsitter Gamba alive.",
            "Replica Funicycle and Do-U-Even-Lift Bro 9000 share Modules only within their own row, so group the Module receivers in that row.",
        ],
        mentions=["Botsitter Gamba", "Replica Funicycle", "Do-U-Even-Lift Bro 9000"],
    ),
    "xochi": dict(
        identity="Ritual countdowns: Rituals tick down each turn (and through Sacrifice), pay out at zero and reset; the rewards revolve around large Guardian units.",
        winCondition="Speed up Rituals with extra plays and Sacrifice for repeated payouts, with Altar of Quetzal finding Guardians on each reset. The core line buffs the Shop (Primordial Exorcist, Flexing Cuicapicqui) and lets the Xolotl Guardian's Ritual absorb those buffed units.",
        positioning=[
            "Guardians are big bodies for the front row.",
            "Ritual accelerators on Kickstart or End Turn go early in the order.",
            "A wide board keeps the action count, and Ritual progress, high.",
        ],
        mentions=["Altar of Quetzal", "Primordial Exorcist", "Flexing Cuicapicqui"],
    ),
    "gulfang": dict(
        identity="A Devour faction: Dragons eat allies to take their stats, and Death effects spawn new Dragons that carry the power forward.",
        winCondition="Feed weak units to one Dragon until it dominates; Ancestral Noxious Drake replaces itself on death with a new Dragon that inherits part of its DMG.",
        positioning=[
            "Place fodder where it will be eaten and keep the growing Dragon in the back until it is huge.",
            "Leave free slots: a summon with no empty slot fizzles, and a dying unit frees only its own slot.",
            "Death-summon chains pair well with Double-Trouble Bjorn from the Neutral dealer.",
            "One front-line body shields the Dragon you are feeding.",
        ],
        mentions=["Ancestral Noxious Drake", "Double-Trouble Bjorn"],
    ),
    "mortimer": dict(
        identity="A death-chain faction: each Undead death buffs all of your Undead, even in the shop and in hand, and Cursed units die after attacking to trigger it on purpose.",
        winCondition="Chain deaths in combat; Baron Von Buffed keeps the chain going because each death brings another Cursed Baron that attacks, dies and buffs again.",
        positioning=[
            "Cursed units go first in the order so their death buff resolves before the rest attacks.",
            "Keep a durable unit in the back to bank the stacked buffs.",
            "Zombie builds: keep summoners such as Zombie Spider Mama and Zombie Baron in the back so they live long enough to summon.",
            "Hurt builds: a unit that hands its stats away on death (Riptide Reaver) should die first; Taunt or Cursed gets it there.",
        ],
        mentions=["Baron Von Buffed", "Zombie Spider Mama", "Zombie Baron", "Riptide Reaver"],
    ),
    "fiddle": dict(
        identity="A Trap and sabotage faction: Goblins summon Traps that punish attackers, recycle them with Revive, and use Confused and Poisoned to hurt the enemy line.",
        winCondition="Build a front of Reviving Traps boosted by Apex Dodo, while Confused and Poisoned wear the enemy down.",
        positioning=[
            "Traps only work when they are attacked, so they belong in the front row.",
            "Confused and Poisoned debuffers can sit behind the Trap wall.",
            "With the Naughty Spanker relic, a Death summoner such as a golden Prize-Winning Shroomer in the front-left slot is destroyed at Kickstart and its Death effect fires.",
        ],
        mentions=["Apex Dodo", "Naughty Spanker", "Prize-Winning Shroomer"],
    ),
    "elyra": dict(
        identity="A spell-casting faction: Focus units hand you their Focus Spell when played and again at each Start Turn, and casting spells feeds Channel (X) and spell-count payoffs.",
        winCondition="Cast as many Focus Spells per turn as you can: Spellweaver Beatrix and Harmonic Astrolabe repeat their buffs per cast, Core-Crystal Astrolabe makes casts permanent, and Strix and Auraweaver grow with spells cast this game.",
        positioning=[
            "Piercing hits every enemy in the target's column, so aim Strix, Talos and Lightweaver Ambrose where enemies line up.",
            "Row buffers want their payoff and its targets in the same row.",
            "Taunt Talos and Binder Ambrose hold the front; Seeker and August Ambrose pass DMG to your weakest unit, so keep that unit worth buffing.",
        ],
        mentions=["Spellweaver Beatrix", "Harmonic Astrolabe", "Core-Crystal Astrolabe", "Strix", "Auraweaver", "Talos", "Lightweaver Ambrose", "Binder Ambrose", "Seeker Ambrose", "August Ambrose"],
    ),
}
KNOWN_NAMES = {c["originalName"] for c in He} | {h["name"] for h in JK} | {q["title"].strip() for q in QK}

PLAN_DEALERS = {re.sub(r"[^a-z]", "", d["key"].lower()): d for d in PLAN.get("dealers", [])}

# seasonal relic rotations (K4) and spell rotations (D4)
rotations = sorted(K4, key=lambda k: k["scheduleConfig"]["startTime"])
LATEST_RELIC_ROT = rotations[-1] if rotations else None

dealers = []
for d in ML:
    route = d["routeName"]
    races = d["races"]
    race = races[0]
    sk = ROUTE_TO_SK.get(route) or RACE_TO_SK.get(race)
    if SK_RACE.get(sk) != race:
        warn(f"dealer {route}: {sk} units are {SK_RACE.get(sk)} but wiki lists races {races}")
    if RACE_TO_SK.get(race) != sk:
        warn(f"dealer {route}: raceType inference gives {RACE_TO_SK.get(race)}, wiki map gives {sk}")
    neutral = race == "Neutral"
    pool = AO.get(sk, {})
    pool_ids = list(pool.get("cards", []))
    if pool and pool.get("total_cards") != len(pool_ids):
        warn(f"{sk}: total_cards {pool.get('total_cards')} != {len(pool_ids)} listed")
    # the wiki hides summon-only cards from the dealer unit list (filter !isSummonCard)
    unit_ids = [i for i in pool_ids if not HE[i].get("isSummonCard")]
    in_pool = set(pool_ids)
    extra = [c["id"] for c in He if c["id"].startswith(sk + "_") and c["id"] not in in_pool]
    summon_ids = [i for i in pool_ids if HE[i].get("isSummonCard")] + [i for i in extra if HE[i].get("isSummonCard")]
    spell_ids = [i for i in extra if i.endswith("_FS")]  # Arcanist Focus Spells
    other_ids = [i for i in extra if i not in summon_ids and i not in spell_ids]

    families = OrderedDict()
    for uid in unit_ids:
        families.setdefault(family_of(uid), []).append(uid)
    tier_dist = Counter()
    for fam, ids in families.items():
        tiers = {HE[i]["tier"] for i in ids}
        if len(tiers) > 1:
            warn(f"{fam}: versions disagree on tier {sorted(tiers)}")
        tier_dist[min(tiers)] += 1

    heroes = sorted((h for h in JK if route in h.get("categories", [])),
                    key=lambda h: (-RARITY_ORDER.get(h["rarity"], 0), h["name"]))
    sig_relics = sorted({q["id"] for q in QK if q["id"].startswith(f"Relic_{sk}_")},
                        key=lambda x: int(x.rsplit("_", 1)[1]))
    race_relics = sorted({q["id"].rsplit("_lvl", 1)[0] for q in QK if q["race"] == race})

    relic_rotations = []
    for rot in rotations:
        sc = rot["scheduleConfig"]
        for s in rot["shopkeeperRelics"]:
            if s["shopkeeperId"] == sk:
                for rid in s["relicIds"]:
                    if rid not in QKI:
                        warn(f"{rot['id']}: relic {rid} not in relic table")
                relic_rotations.append(dict(id=rot["id"], start=iso(sc["startTime"]),
                                            end=iso(sc["startTime"] + sc["duration"]), relicIds=s["relicIds"]))
    latest = relic_rotations[-1]["relicIds"] if relic_rotations else []

    pd = PLAN_DEALERS.get(re.sub(r"[^a-z]", "", route.lower()))
    comm = COMMUNITY.get(route)
    if comm:
        for n in comm["mentions"]:
            if n not in KNOWN_NAMES:
                warn(f"community summary for {route} mentions unknown name {n!r}")
    entry = OrderedDict(
        route=route,
        name=d["dealerName"],
        faction=race,
        races=races,
        neutral=neutral,
        image=img(f"home/dealer/{d['imageName'].rsplit('.', 1)[0]}"),
        raceIcon=img(f"icons/Race_{race}"),
        dealerNo=int(sk.split("_")[1]),
        shopkeeperId=sk,
        wikiUrl=f"{WIKI}/dealer/{route}",
        poolSize=len(pool_ids),
        unitCount=len(unit_ids),
        familyCount=len(families),
        tierDistribution={str(t): tier_dist[t] for t in sorted(tier_dist)},
        unitIds=unit_ids,
        families=[dict(id=f, versions=ids) for f, ids in families.items()],
        summonIds=summon_ids,
        otherIds=other_ids,
        spellIds=spell_ids,
        heroIds=[h["id"] for h in heroes],
        heroCount=len(heroes),
        relicIds=latest,
        relicRotationId=relic_rotations[-1]["id"] if relic_rotations else None,
        relicRotations=relic_rotations,
        signatureRelicIds=sig_relics,
        raceRelicIds=race_relics,
        emoji=(pd or {}).get("emoji"),
        communitySummary=(None if not comm else OrderedDict(
            identity=comm["identity"], winCondition=comm["winCondition"], positioning=comm["positioning"],
            source="community", sourceUrl=PLANNER,
            note="Written for this guide; strategy opinions, not official text.")),
    )
    if neutral:
        entry["notes"] = ["The Neutral dealer has no heroes or relics (official wiki).",
                          "Every run includes the Neutral dealer next to 3 randomly chosen faction dealers (Overhaul FAQ)."]
    dealers.append(entry)

assert len({d["dealerNo"] for d in dealers}) == len(dealers), "duplicate SK numbers"
dump("dealers.json", dealers)

# ================================================================= KEYWORDS
GLOSS = {g["kw"]: g["desc"] for g in PLAN.get("glossary", [])}
# Community clarifications, reworded for this guide from the planner's positioning notes
# (tested by its maintainers; not printed in the game).
KW_COMMUNITY = {
    "Taunt": "Taunt ignores back-row shielding: a Taunt unit in the back row is just as targetable as one in front.",
    "Flying": "Flying aims at the back row when it can, but must still deal with enemy Taunt units first.",
    "Ranged": "Ranged does not reach the back row by itself; it only avoids return damage. Ranged together with Flying does reach the back row (Taunt still comes first).",
    "Stealth": "A Stealth unit cannot be attacked directly while a non-Stealth ally stands, and loses Stealth when it attacks. It does not stop Cleave splash, Overwhelm spill or ability damage.",
    "Cleave": "Cleave hits the target's neighbours in the same row for full damage (hitting slot 2 also hits slots 1 and 3).",
    "Overwhelm": "Excess damage spills once onto one random enemy; it does not chain further.",
    "First Strike": "First Strike only skips the return hit when the attack kills its target; it does nothing while defending.",
    "Barrier": "Barrier is removed by the first damage of any kind: an attack, Cleave splash, Overwhelm spill or an ability.",
    "Berserk": "Incoming damage is taken from DMG before it touches HP.",
    "Rage": "Rage keeps HP at 1 or more only during this unit's own attack, not when it is attacked.",
    "Multistrike": "The unit attacks twice and picks a new target for the second attack.",
    "Combo": "Triggers when you play a card of any faction whose Tier is equal to or higher than the Combo unit's Tier, so play low-Tier Combo units first.",
    "Frostbite": "A Frostbitten unit's damage is nullified until it attacks or takes damage.",
    "Cursed": "The unit dies right after it attacks, which can be used on purpose to set off Death payoffs.",
    "Confused": "Exclusive to Goblin units (Fiddle).",
    "Heckle": "Exclusive to Goblin units (Fiddle).",
    "Poisoned": "Exclusive to Goblin units (Fiddle).",
}


def usage_block(u: dict) -> dict:
    refs = u.get("image") or []
    imgs = [img(entity_key(r)) for r in refs]
    texts = [clean_html(t) for t in (u.get("content") or []) if clean_html(t)]
    title = u.get("title")
    if isinstance(title, list):
        title = " ".join(clean_html(t) for t in title if clean_html(t))
    elif isinstance(title, str):
        title = clean_html(title)
    out = OrderedDict()
    if title:
        out["title"] = title
    out["cardIds"] = [r for r in refs if not r.startswith("/") and "." not in r]
    out["images"] = [i for i in imgs if i]
    out["text"] = "\n".join(texts)
    return out


# Treasure art files with no T4 name entry; names read off the card art (tools/transcriptions/card_text.json).
TREASURE_ART_NAMES = {"Treasure_Chest_Gain_Gold": "Pieces of Eight", "Treasure_Chest_Make_Card_Gold": "Gilded Compass"}
latest_spell_rot = max(D4, key=lambda s: s["startTime"]) if D4 else None
keywords = []
for o in OR:
    name = o["title"]
    detail = [clean_html(x) for x in o.get("description_detail", []) if clean_html(x)]
    k = OrderedDict(
        name=name,
        slug=slugify(name),
        text=clean_html(o.get("description", "")),
        details=detail[1:] if detail and detail[0].rstrip(".") == clean_html(o.get("description", "")).rstrip(".") else detail,
        image=img(asset_key(o.get("image_name"))) if o.get("image_name") else None,
        usage=[usage_block(u) for u in o.get("using", [])],
        supporting=[usage_block(u) for u in o.get("supporting", [])],
        source="official",
        sourceUrl=f"{WIKI}/tips&tricks/keywords/" + quote(o["link"] if o.get("link") and "/" not in o["link"] else name),
    )
    if o.get("notKeyword"):
        k["notKeyword"] = True
    if o.get("showAtHome"):
        k["featured"] = True
    if o.get("treasure"):
        k["treasures"] = []
        for t in o["treasure"]:
            for r in t.get("image", []):
                rid = r.rsplit(".", 1)[0]
                base = rid[:-5] if rid.endswith("_Gold") and rid[:-5] in T4I else rid
                if base in T4I:
                    k["treasures"].append(dict(id=rid, name=T4I[base]["name"], golden=base != rid,
                                               image=img(f"items/{rid}")))
                else:  # not in the T4 name table; the wiki loads /assets/img/treasures/<file>
                    golden = rid.endswith("_Gold_Gold")
                    plain = rid[:-5] if golden else rid
                    nm = TREASURE_ART_NAMES.get(plain)
                    if not nm:
                        warn(f"treasure {r!r} has no name entry")
                    k["treasures"].append(dict(id=rid, name=nm, golden=golden, image=img(f"treasures/{rid}"),
                                               nameSource="card-art transcription" if nm else None))
    if o.get("modules"):
        k["modules"] = [dict(title=g["title"], images=[i for i in (img(entity_key(r)) for r in g.get("image", [])) if i])
                        for g in o["modules"]]
    if o.get("spells"):
        rot_ids = latest_spell_rot["spellIds"] if latest_spell_rot else []
        k["spellGroups"] = [dict(title=g["title"], rarity=g["rarity"],
                                 spellIds=[s for s in rot_ids if TCI.get(s, {}).get("rarity") == g["rarity"]])
                            for g in o["spells"]]
        k["spellRotationId"] = latest_spell_rot["id"] if latest_spell_rot else None
    g = GLOSS.get(name)
    if g and g.strip() != o.get("description", "").strip():
        k["communityText"] = g
    if name in KW_COMMUNITY:
        k["communityNotes"] = [KW_COMMUNITY[name]]
        k["communitySourceUrl"] = PLANNER
    keywords.append(k)

wiki_titles = {o["title"] for o in OR}
for kw, desc in GLOSS.items():
    if kw not in wiki_titles:
        keywords.append(OrderedDict(name=kw, slug=slugify(kw), text=desc, details=[], image=None, usage=[],
                                    supporting=[], source="community", sourceUrl=PLANNER))

# Card-data terms: tags in the official card data (He.cardKeyWords) or common card-text words that have no
# official keyword entry. Text quotes official card text only; any reading of it is labelled as ours.
HE_BY_ID = {c["id"]: c for c in He}


def tagged(tag):
    return sorted(c["id"] for c in He if tag in (c.get("cardKeyWords") or []) and not c["id"].endswith("_Gold"))


def he_name(i):
    return (HE_BY_ID.get(i) or {}).get("originalName", i)


CARD_TERMS = [
    ("Double Strike",
     "Not an official keyword. The official card data tags Saya's Chosen (SK_7_18_3) with \"Double Strike\", but no "
     "keyword entry of that name exists and the card's own text starts with \"Multistrike.\" Our reading: it is "
     "Multistrike under an old label."),
    ("Brew",
     "Not an official keyword: a spell that Barmund's Dwarves hand out. Brew reads \"Give a unit +1/+1.\" and "
     "Splash-Brew reads \"Give an ally a Brew that splashes twice.\" A unit's Cheers ability triggers when a Brew is "
     "played on it (official Cheers keyword)."),
    ("Recall",
     "Not an official keyword: a spell. Recall reads \"Return an Elf to your hand.\" Roni's Recalling Everglow and Echo Weaver "
     "create it. A returned Elf can be played again, so its Play ability triggers again."),
    ("Trap",
     "Not an official keyword: a card-data tag on one Toxic Trap record (Trap_2_2). Traps are Fiddle's Goblin "
     "summons: Tumbler Trap, Toxic Trap, Booby Trap and Flinger Trap. Goblin abilities summon them (for example "
     "\"summon a Toxic Trap\"), and each has its own Death or Ambush effect."),
]
for name, text in CARD_TERMS:
    ids = tagged(name)
    keywords.append(OrderedDict(
        name=name, slug=slugify(name), text=text, details=[], image=None,
        usage=[OrderedDict(cardIds=ids, images=[i for i in (img(f"cards/{x}") or img(f"items/{x}") for x in ids) if i],
                           text="Cards tagged " + name + " in the official data: " + ", ".join(he_name(x) for x in ids) + ".")]
        if ids else [],
        supporting=[], source="card-data", sourceUrl=WIKI + "/cards"))

# Official card data spells some keyword tags differently from the keyword titles; record the aliases so lookups match.
KW_ALIASES = {"Heckle": ["Heckle (X)"], "Dragon Jam (X)": ["Dragon Jam(X)"], "Ritual": ["Ritual(X)"]}
for k in keywords:
    if k["name"] in KW_ALIASES:
        k["aliases"] = KW_ALIASES[k["name"]]
dump("keywords.json", keywords)

# ================================================================= OFFICIAL GUIDES
def guide_sections(blocks, slug):
    secs = []
    for b in blocks:
        paras, images = [], []
        for c in b.get("content", []):
            ip = c.get("imagePath")
            for p in (ip if isinstance(ip, list) else [ip] if ip else []):
                images.append(img(asset_key(p)))
            for line in c.get("description", []) or []:
                t = clean_html(line)
                if t:
                    paras.append(t)
        images = [i for i in images if i]
        secs.append(OrderedDict(title=b["title"], paragraphs=paras, image=images[0] if images else None, images=images))
    return secs


def faq_sections(block):
    secs = []
    for grp in block["content"]:
        qa, cur = [], None
        for line in grp["description"] + [""]:
            t = clean_html(line)
            if not t:
                if cur:
                    qa.append(cur)
                cur = None
                continue
            if cur is None:
                cur = OrderedDict(q=t, a=[])
            else:
                cur["a"].append(t)
        paras = []
        for x in qa:
            paras.append(f"**{x['q']}**")
            paras.extend(x["a"])
        secs.append(OrderedDict(title=grp["question"], paragraphs=paras, image=None, images=[], qa=qa))
    return secs


IDX = {g["linkDetail"].rsplit("/", 1)[-1]: g for g in GUIDE_INDEX}


def idx(slug, key):
    g = IDX.get(slug, {})
    if key == "image":
        return img(asset_key(g.get("imagePath")))
    return g.get(key)


ATTR = "Official text from the Arcane Rush wiki by Gear Games, reproduced for reference."
FMT = "paragraphs use light markdown: '**bold**', '- ' bullet items, '1. ' numbered items, 3-space indent = continuation"
guides = [
    OrderedDict(slug="beginner", title="Beginner Guide", wikiTitle="Beginner's Guide",
                description=idx("beginner", "description"), date=idx("beginner", "date"), cover=idx("beginner", "image"),
                sourceUrl=f"{WIKI}/guide/beginner", attribution=ATTR, status="published",
                sections=guide_sections(BEGINNER, "beginner")),
    OrderedDict(slug="overhaul-faq", title=FAQ[0]["title"].title().replace("Faq", "FAQ"), wikiTitle=FAQ[0]["title"],
                description=idx("overhaul-faq", "description"), date=idx("overhaul-faq", "date"), cover=idx("overhaul-faq", "image"),
                sourceUrl=f"{WIKI}/guide/overhaul-faq", attribution=ATTR, status="published",
                sections=faq_sections(FAQ[0])),
    OrderedDict(slug="clan-war", title="Clan War Guide", wikiTitle="Clan War",
                description=idx("clan-war", "description"), date=idx("clan-war", "date"), cover=idx("clan-war", "image"),
                sourceUrl=f"{WIKI}/guide/clan-war", attribution=ATTR, status="published",
                sections=guide_sections(CLANWAR, "clan-war")),
]
# Gauntlet guide: the bundle renders only a placeholder for this route.
gm = re.search(r"Uk=\(\)=>.*?title:\"Gauntlet Guide\".*?children:\"(Coming [^\"]+)\"", BUNDLE, re.S)
placeholder = re.search(r"children:\"(Coming [A-Z][a-z]+ \d+(?:st|nd|rd|th)?, \d{4})\"", BUNDLE)
guides.append(OrderedDict(
    slug="gauntlet", title="Gauntlet Guide", wikiTitle="Gauntlet Guide",
    description=idx("gauntlet", "description"), date=idx("gauntlet", "date"), cover=idx("gauntlet", "image"),
    sourceUrl=f"{WIKI}/guide/gauntlet", attribution=ATTR, status="placeholder",
    sections=[OrderedDict(title="Gauntlet Guide", paragraphs=[
        f"The official wiki page shows only a placeholder: \"{placeholder.group(1) if placeholder else 'Coming soon'}\".",
        "Official facts about Gauntlet elsewhere on the wiki: Spells are used in both Clan War and Gauntlet (Spells codex), "
        "and the Overhaul FAQ says the Gauntlet system was redesigned to return in Season 2 with a shorter time commitment "
        "and fixes for unbalanced matchmaking and inactive opponents."], image=None, images=[])],
))
# Code of conduct
coc_secs = []
for b in CONDUCT:
    paras = [clean_html(x) for x in b.get("intro", []) if clean_html(x)]
    paras = [p.replace("[Terms of Service]", "Terms of Service") for p in paras]
    qa = []
    for c in b.get("content", []):
        items = [clean_html(x) for x in c.get("description", []) if clean_html(x)]
        qa.append(OrderedDict(q=c["question"], a=items))
        paras.append(f"**{c['question']}**")
        paras.extend(f"- {x}" for x in items)
    paras.extend(clean_html(x) for x in b.get("conclude", []) if clean_html(x))
    coc_secs.append(OrderedDict(title=b["title"], paragraphs=paras, image=None, images=[], qa=qa))
guides.append(OrderedDict(slug="code-of-conduct", title="Code of Conduct", wikiTitle="Code of Conduct",
                          description="Rules of behaviour and the account penalties Gear Games may apply.",
                          date=None, cover=None, sourceUrl=f"{WIKI}/about/code-of-conduct", attribution=ATTR,
                          status="published", sections=coc_secs,
                          links=[dict(label="Terms of Service", url="https://geargames.com/termsofservice")]))


# Home page + small JSX texts (Tips hub blurbs, contact page, packs page)
def jsx_text(pattern, default=None):
    mm = re.search(pattern, BUNDLE, re.S)
    return mm.group(1) if mm else default


home_intro = jsx_text(r"className:\"yellow-text\",children:\"ARCANE RUSH\"\}\),\" \",\"(is a PvP-focused[^\"]+)\"")
stats_m = re.search(r"x_=\{patchVersion:\"([^\"]+)\",factionsCount:(\d+),cardsCount:(\d+)\}", BUNDLE)
contact_p = jsx_text(r"children:\"CONTACT US\"\}\),s\.jsx\(\"p\",\{children:\"([^\"]+)\"")
pack_note = "Featured Units have a 50% chance to appear when you pull from <pack name>." if "Featured Units have a 50% chance" in BUNDLE else None
about = [
    OrderedDict(title="About the game", paragraphs=[f"ARCANE RUSH {home_intro}"] if home_intro else [], image=None, images=[]),
]
if stats_m:
    about.append(OrderedDict(title="Wiki snapshot", paragraphs=[
        f"Latest Patch: {stats_m.group(1)}", f"Factions Available: {stats_m.group(2)}", f"Cards: {stats_m.group(3)}"],
        image=None, images=[], stats=dict(patchVersion=stats_m.group(1), factionsCount=int(stats_m.group(2)),
                                          cardsCount=int(stats_m.group(3)))))
if contact_p:
    about.append(OrderedDict(title="Contact", paragraphs=[
        contact_p, "Information: support@geargames.com",
        "You can also find more information on our Discord server!"], image=None, images=[]))
if pack_note:
    about.append(OrderedDict(title="Card packs", paragraphs=[pack_note], image=None, images=[]))
spells_kw = next((o for o in OR if o["title"] == "Spells"), None)
if spells_kw:
    about.append(OrderedDict(title="Spells", paragraphs=[clean_html(spells_kw["description"])], image=None, images=[]))
guides.append(OrderedDict(slug="about", title="About Arcane Rush (official wiki home)", wikiTitle="Home",
                          description="Official game description and wiki snapshot numbers.", date=None, cover=None,
                          sourceUrl=WIKI, attribution=ATTR, status="published", sections=about,
                          note="The home text says '260+ units from 13 different factions' while the snapshot counter lists 14 factions; both are reproduced as published."))
guides_out = dict(format=FMT, attribution=ATTR,
                  index=[dict(slug=g["linkDetail"].rsplit("/", 1)[-1], title=g["title"], date=g["date"],
                              description=g["description"], cover=img(asset_key(g["imagePath"])),
                              sourceUrl=WIKI + g["linkDetail"]) for g in GUIDE_INDEX],
                  guides=guides)
dump("guides_official.json", guides_out)

# ================================================================= RULES
def to_points(lines, section_title):
    """Collapse bullet lists under their lead-in line. Returns list of (subtitle|None, [points])."""
    groups = [[None, []]]
    i = 0
    plain = [strip_md(x) if x.startswith("- ") else x.replace("**", "").strip() for x in lines]
    is_b = [x.startswith("- ") for x in lines]
    while i < len(lines):
        t = plain[i]
        if not is_b[i] and i + 1 < len(lines) and is_b[i + 1]:
            items = []
            j = i + 1
            while j < len(lines) and is_b[j]:
                items.append(plain[j].rstrip("."))
                j += 1
            if not t.endswith(":") and len(t) < 60 and not t.endswith("."):
                groups.append([t, [x + "." for x in items]])  # sub-heading
            else:
                lead = t if t.endswith(":") else t + ":"
                groups[-1][1].append(lead + " " + "; ".join(items) + ".")
            i = j
            continue
        groups[-1][1].append(t)
        i += 1
    return [(s, p) for s, p in groups if p or s]


official_rules = []
for slug, blocks, topic in (("beginner", BEGINNER, "Game run"), ("clan-war", CLANWAR, "Clan War")):
    for sec in guide_sections(blocks, slug):
        lines = []
        for x in sec["paragraphs"]:
            if x.startswith("   ") and lines:  # continuation of the numbered item above
                lines[-1] = lines[-1].rstrip() + " " + x.strip()
            else:
                lines.append(x.strip())
        parts = to_points(lines, sec["title"]) or [(None, [])]
        for n, (sub, pts) in enumerate(parts):
            official_rules.append(OrderedDict(
                title=sec["title"] if not sub else f"{sec['title']}: {sub}",
                topic=topic, points=pts,
                image=sec["image"] if n == 0 else None,
                images=sec["images"] if n == 0 else [],
                source="official", sourceUrl=f"{WIKI}/guide/{slug}"))
if spells_kw:
    official_rules.append(OrderedDict(title="Spells", topic="Game run", points=[clean_html(spells_kw["description"])],
                                      image=None, images=[], source="official", sourceUrl=f"{WIKI}/tips&tricks/keywords/Spells"))

pos = PLAN.get("positioning", {})
community_rules = [
    OrderedDict(title="Board layout and targeting", topic="Combat", points=[
        "The board has six slots in two rows of three: slots 1-3 in front, 4-6 behind.",
        "Shielding works per column, not per row: slot 1 covers slot 4, slot 2 covers slot 5 and slot 3 covers slot 6. If slot 2 is empty or dead, slot 5 is exposed even while slots 1 and 3 stand.",
        "The two sides alternate, one attack at a time, in slot order 1 to 6.",
        "An attacker chooses uniformly at random among the targets it is allowed to hit.",
        "A unit summoned into a dead unit's slot takes over that slot's place in the attack order.",
    ]),
    OrderedDict(title="Keyword interactions", topic="Combat", points=[KW_COMMUNITY[k] for k in (
        "Taunt", "Flying", "Ranged", "Stealth", "Cleave", "Overwhelm", "First Strike", "Barrier", "Berserk", "Rage", "Multistrike")]),
    OrderedDict(title="Faction mechanics in practice", topic="Factions", points=[
        "Combo (Elf): playing any card of equal or higher Tier than the Combo unit triggers it, whatever the card's faction.",
        "Frostbite (Nord): the affected unit deals no damage until it attacks or is damaged.",
        "Cursed (Undead): the unit dies right after attacking, which Undead decks use to fire Death payoffs.",
        "The Neutral dealer is present in every run, so payoffs that count different factions on your board are dependable.",
    ]),
    OrderedDict(title="Dealer unit counts", topic="Dealers", points=[
        "Each dealer has 20 unit slots, and every unit comes in several card versions (rarities/variants) you choose between in your deck.",
        "Tier spread per dealer can be checked on each dealer page (tierDistribution in dealers.json, computed from official data).",
    ]),
]
for r in community_rules:
    r["source"] = "community"
    r["sourceUrl"] = PLANNER
    r["note"] = "Community-tested behaviour reworded for this guide; not printed in the game."
community_rules[3]["source"] = "derived"
community_rules[3]["note"] = "Derived from official dealer card pools; see Overhaul FAQ for the 20-unit loadout."
dump("rules.json", dict(official=official_rules, community=community_rules))

# ================================================================= PACKS
SK_TO_ROUTE = {f"SK_{d['dealerNo']}": d["route"] for d in dealers}
packs = []
for p in BS:
    ids = p["cardIds"]
    bad = [i for i in ids if i not in HE]
    if bad:
        warn(f"pack {p['packName']}: unknown card ids {bad}")
    dl = []
    for i in ids:
        r = SK_TO_ROUTE.get("_".join(i.split("_")[:2]))
        if r and r not in dl:
            dl.append(r)
    packs.append(OrderedDict(
        name=p["packName"], route=p["routeName"], icon=img(f"gacha/{p['iconName'].rsplit('.', 1)[0]}"),
        active=bool(p.get("isActive", False)), cardIds=ids, cardCount=len(ids), dealers=dl,
        note="Featured Units have a 50% chance to appear when you pull from this pack (official wiki).",
        sourceUrl=f"{WIKI}/gacha-pack/{p['routeName']}"))
dump("packs.json", packs)

# ================================================================= VIDEOS
ROUTE_BY_NAME = {d["name"].lower(): d["route"] for d in dealers}
RACES = {d["faction"] for d in dealers}
videos = []
for v in OK_VIDEOS:
    parts = [x.strip() for x in v.get("channel", "").split("|") if x.strip()]
    dealer = ROUTE_BY_NAME.get(parts[0].lower()) if parts else None
    races = []
    for x in parts[1:]:
        r = x[:-1] if x.endswith("s") and x[:-1] in RACES else x
        races.append(r)
        if r not in RACES:
            warn(f"video {v['id']}: unknown race tag {x!r}")
    videos.append(OrderedDict(
        id=v["id"], ytId=v["yt_id"], title=v["title"], url=v["url"], embedUrl=v["embedUrl"],
        thumbnail=v["thumbnail"], date=v["date"], language=v["language"],
        dealer=dealer, races=races, tag=v.get("channel"),
        stats=dict(views=v["views"], likes=v["likes"], comments=v["comments"]),
    ))
videos.sort(key=lambda x: x["date"], reverse=True)
dump("videos.json", dict(
    note="Gameplay videos curated on the official wiki (/tips&tricks/gameplayvideos). 'tag' is the wiki's 'Dealer | Race' label; stats are a snapshot from the wiki data.",
    sourceUrl=f"{WIKI}/tips&tricks/gameplayvideos", videos=videos))

# ================================================================= LINKS
urls = set(re.findall(r"https?://[^\s\"'`)]+", BUNDLE))


def have(u):
    if u not in urls:
        warn(f"link not found in bundle: {u}")
    return u


social = [OrderedDict(name=s["alt"], url=s["link"], icon=img(asset_key(s["image"]))) for s in SOCIAL]
links = OrderedDict(
    game=OrderedDict(name="ARCANE RUSH: Auto Battler", aliases=["Arcane Rush: Battlegrounds", "Arcane Rush"],
                     developer="Gear Games", steamAppId=3039040, iosAppId="id6448436365",
                     androidPackage="com.alleylabs.battlegrounds"),
    official=[
        OrderedDict(name="Official Wiki", url=WIKI),
        OrderedDict(name="Club Shop", url=have("https://shop.arcanerush.geargames.com/"),
                    icon=img("icons/Club_coin_icon")),
        OrderedDict(name="Support email", url="mailto:support@geargames.com"),
        OrderedDict(name="Contact form (wiki)", url=f"{WIKI}/about/contact-us"),
        OrderedDict(name="Code of Conduct (wiki)", url=f"{WIKI}/about/code-of-conduct"),
        OrderedDict(name="Terms of Service", url=have("https://geargames.com/termsofservice")),
    ],
    stores=[
        OrderedDict(platform="Google Play", url=have("https://play.google.com/store/apps/details?id=com.alleylabs.battlegrounds&hl=en"),
                    badge=img("button/btn_Google")),
        OrderedDict(platform="App Store", url=have("https://apps.apple.com/vn/app/arcane-rush-battlegrounds/id6448436365?l=en"),
                    badge=img("button/btn_Apple")),
        OrderedDict(platform="Steam", url=have("https://store.steampowered.com/app/3039040/Arcane_Rush/"),
                    badge=img("button/btn_Steam")),
    ],
    social=social,
    discord=OrderedDict(invite=have("https://discord.gg/sbDXPEhUE4"), alt=have("https://discord.com/invite/sbDXPEhUE4")),
    forms=[OrderedDict(
        name="Wiki 'APPLY NOW' form",
        url=have("https://docs.google.com/forms/d/e/1FAIpQLSerWBiaH4jszTLJwtyRrJRfoQFZfa_0OutRBAH0O2NxvlYnvg/viewform?usp=header"),
        description="Google Form linked from the official wiki home banner, captioned 'To better support you and your community!'. Its exact purpose is not stated on the wiki.")],
    community=[
        OrderedDict(name="Arcane Rushed (community planner)", url=PLANNER, note="Fan tool; source of card effect text and community tiers."),
    ] + ([OrderedDict(name="Arcane Rush Book (community)", url=PLAN["book"]["source"])] if PLAN.get("book", {}).get("source") else []),
)
dump("links.json", links)

# ================================================================= VALIDATION
problems = []


def walk(o, path="$"):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, f"{path}[{i}]")
    elif isinstance(o, str) and o.startswith("/img/"):
        key = o[5:-5]
        if MANIFEST_KEYS is not None and key not in MANIFEST_KEYS:
            problems.append(f"{path}: {o} not in manifest")


for name, data in (("dealers", dealers), ("keywords", keywords), ("guides", guides_out),
                   ("packs", packs), ("links", links)):
    walk(data, name)

checks = {
    "dealers": len(dealers),
    "dealers_with_heroes": sum(1 for d in dealers if d["heroIds"]),
    "units_in_pools": sum(d["poolSize"] for d in dealers),
    "heroes_assigned": sum(d["heroCount"] for d in dealers),
    "keywords": len(keywords),
    "keywords_with_image": sum(1 for k in keywords if k["image"]),
    "official_rules": len(official_rules),
    "community_rules": len(community_rules),
    "guides": len(guides),
    "guide_sections": sum(len(g["sections"]) for g in guides),
    "packs": len(packs),
    "videos": len(videos),
    "images": dict(IMG_STATS),
    "manifest": "present" if MANIFEST_KEYS is not None else "absent (paths unverified)",
}
for d in dealers:
    if not d["neutral"] and (not d["heroIds"] or not d["communitySummary"]):
        problems.append(f"dealer {d['route']} missing heroes or summary")
    if d["poolSize"] == 0:
        problems.append(f"dealer {d['route']} has empty pool")
for k in keywords:
    if not k["text"]:
        problems.append(f"keyword {k['name']} has no text")

print(json.dumps(checks, indent=1))
for w in WARN:
    print("WARN", w)
for p in problems[:50]:
    print("PROBLEM", p)
if len(problems) > 50:
    print(f"... {len(problems) - 50} more problems")
