"""Track what changed in the game data between refreshes, and which guides each change touches.

Commands (run from the repo root):
  python3 -I tools/data_changes.py snapshot        # copy src/data/*.json -> tools/.cache/snapshots/<UTC stamp>/
  python3 -I tools/data_changes.py diff [--from DIR] # compare newest snapshot (or DIR) with src/data/ now;
                                                    # prepends a change set to src/data/changes.json and writes
                                                    # tools/.cache/reports/<stamp>.md
  python3 -I tools/data_changes.py impact [--set ID] # for a change set (default: newest), list guide files that
                                                    # reference each changed thing (via [[type:Name]] links)
  python3 -I tools/data_changes.py list             # list snapshots and recorded change sets

Change kinds: added, removed, buff, nerf, rework, changed (metadata only), rotation.
Stdlib only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "src" / "data"
CONTENT = ROOT / "src" / "content"
SNAPS = ROOT / "tools" / ".cache" / "snapshots"
REPORTS = ROOT / "tools" / ".cache" / "reports"
CHANGES = DATA / "changes.json"
KEEP_SETS = 30

# entity -> (file, wrapper key, id field, fields to compare, stat fields used for buff/nerf, text fields => rework)
ENTITIES = {
    "unit": ("units.json", "units", "id",
             ["name", "dealer", "tier", "rarity", "attack", "health", "goldenAttack", "goldenHealth", "keywords",
              "effect", "goldenEffect", "inPool", "communityTier"],
             ["attack", "health", "goldenAttack", "goldenHealth"], ["effect", "goldenEffect", "keywords"]),
    "hero": ("heroes.json", "heroes", "id",
             ["name", "dealer", "rarity", "abilityType", "abilityName", "abilityText", "goldCost", "community.tier"],
             [], ["abilityText", "abilityType", "goldCost"]),
    "relic": ("relics.json", "relics", "id", ["name", "dealer", "shopTier", "levels.text", "rotations"], [], ["levels.text"]),
    "spell": ("spells.json", "spells", "id", ["name", "rarity", "text", "rotations"], [], ["text"]),
    "keyword": ("keywords.json", "keywords", "name", ["text"], [], ["text"]),
    "dealer": ("dealers.json", "dealers", "route", ["name", "faction", "unitIds#", "heroIds#", "relicIds#"], [], []),
    "item": ("items.json", "items", "id", ["name", "kind"], [], []),
}
REF_TYPE = {"unit": "unit", "hero": "hero", "relic": "relic", "spell": "spell", "keyword": "kw", "dealer": "dealer", "item": "item"}


def now_stamp() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def load(path: Path, key: str) -> list[dict]:
    if not path.exists():
        return []
    d = json.loads(path.read_text())
    if isinstance(d, dict):
        d = d.get(key, [])
    return d if isinstance(d, list) else []


def get(rec: dict, field: str):
    if field.endswith("#"):
        v = rec.get(field[:-1])
        return len(v) if isinstance(v, list) else v
    if field == "levels.text":
        return [lv.get("text") for lv in rec.get("levels", [])]
    if "." in field:
        a, b = field.split(".", 1)
        v = rec.get(a)
        return v.get(b) if isinstance(v, dict) else None
    return rec.get(field)


def num(v) -> float:
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def classify(kind: str, changed: dict, stat_fields: list[str], text_fields: list[str]) -> str:
    if any(f in changed for f in text_fields):
        return "rework"
    stats = [f for f in stat_fields if f in changed]
    if stats:
        delta = sum(num(changed[f][1]) - num(changed[f][0]) for f in stats)
        if delta > 0:
            return "buff"
        if delta < 0:
            return "nerf"
    if kind == "relic" and set(changed) == {"rotations"} or kind == "spell" and set(changed) == {"rotations"}:
        return "rotation"
    return "changed"


def diff_dirs(old: Path, new: Path) -> list[dict]:
    out: list[dict] = []
    for kind, (fname, key, idf, fields, stats, texts) in ENTITIES.items():
        a = {str(r.get(idf)): r for r in load(old / fname, key)}
        b = {str(r.get(idf)): r for r in load(new / fname, key)}
        for i in sorted(b.keys() - a.keys()):
            r = b[i]
            out.append({"entity": kind, "id": i, "name": r.get("name", i), "dealer": r.get("dealer") or (r.get("route") if kind == "dealer" else None), "kind": "added", "fields": {}})
        for i in sorted(a.keys() - b.keys()):
            r = a[i]
            out.append({"entity": kind, "id": i, "name": r.get("name", i), "dealer": r.get("dealer") or (r.get("route") if kind == "dealer" else None), "kind": "removed", "fields": {}})
        for i in sorted(a.keys() & b.keys()):
            ch = {f: [get(a[i], f), get(b[i], f)] for f in fields if get(a[i], f) != get(b[i], f)}
            if ch:
                r = b[i]
                out.append({"entity": kind, "id": i, "name": r.get("name", i), "dealer": r.get("dealer") or (r.get("route") if kind == "dealer" else None),
                            "kind": classify(kind, ch, stats, texts), "fields": ch})
    # season calendar: new months / rotations
    def months(p: Path) -> dict:
        if not (p / "seasons.json").exists():
            return {}
        d = json.loads((p / "seasons.json").read_text())
        return {m["month"]: m for m in d.get("months", [])} if isinstance(d, dict) else {}
    ma, mb = months(old), months(new)
    for m in sorted(mb.keys() - ma.keys()):
        out.append({"entity": "season", "id": m, "name": mb[m].get("name", m), "dealer": None, "kind": "added", "fields": {"seasonNumber": [None, mb[m].get("seasonNumber")]}})
    return out


def summarize(changes: list[dict]) -> dict:
    s: dict = {}
    for c in changes:
        s.setdefault(c["entity"], {}).setdefault(c["kind"], 0)
        s[c["entity"]][c["kind"]] += 1
    return s


def latest_snapshot() -> Path | None:
    snaps = sorted(p for p in SNAPS.glob("*") if p.is_dir()) if SNAPS.exists() else []
    return snaps[-1] if snaps else None


def fmt(v) -> str:
    if isinstance(v, list):
        return "; ".join("—" if x is None else str(x) for x in v) or "∅"
    return "—" if v is None else str(v)


def report_md(cs: dict) -> str:
    lines = [f"# Data changes {cs['id']}", "", f"Compared snapshot `{cs['from']}` with `src/data` at {cs['to']}.", ""]
    if not cs["changes"]:
        lines.append("No differences.")
        return "\n".join(lines) + "\n"
    lines += ["## Summary", ""]
    for ent, kinds in cs["summary"].items():
        lines.append(f"- **{ent}**: " + ", ".join(f"{k} {n}" for k, n in sorted(kinds.items())))
    order = ["added", "removed", "rework", "buff", "nerf", "rotation", "changed"]
    for kind in order:
        rows = [c for c in cs["changes"] if c["kind"] == kind]
        if not rows:
            continue
        lines += ["", f"## {kind.capitalize()} ({len(rows)})", ""]
        for c in rows[:400]:
            head = f"- {c['entity']} **{c['name']}** (`{c['id']}`{', ' + c['dealer'] if c.get('dealer') else ''})"
            if c["fields"]:
                head += ": " + "; ".join(f"{f}: {fmt(o)} → {fmt(n)}" for f, (o, n) in c["fields"].items())
            lines.append(head)
        if len(rows) > 400:
            lines.append(f"- … {len(rows) - 400} more (see src/data/changes.json)")
    return "\n".join(lines) + "\n"


def cmd_snapshot(_args) -> None:
    dest = SNAPS / now_stamp()
    dest.mkdir(parents=True)
    n = 0
    for f in DATA.glob("*.json"):
        if f.name != "changes.json":
            shutil.copy2(f, dest / f.name)
            n += 1
    print(f"Snapshot saved: {dest.relative_to(ROOT)} ({n} files)")


def cmd_diff(args) -> None:
    old = Path(args.from_dir) if args.from_dir else latest_snapshot()
    if not old or not old.exists():
        sys.exit("No snapshot to compare against. Run `snapshot` before refreshing the data.")
    changes = diff_dirs(old, DATA)
    stamp = now_stamp()
    cs = {"id": stamp, "from": old.name, "to": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
          "summary": summarize(changes), "changes": changes}
    sets = json.loads(CHANGES.read_text()) if CHANGES.exists() else []
    if changes:
        sets = [cs] + [s for s in sets if s.get("from") != old.name][: KEEP_SETS - 1]
        CHANGES.write_text(json.dumps(sets, ensure_ascii=False, indent=1))
    REPORTS.mkdir(parents=True, exist_ok=True)
    rp = REPORTS / f"{stamp}.md"
    rp.write_text(report_md(cs))
    print(f"{len(changes)} changes vs snapshot {old.name}. Report: {rp.relative_to(ROOT)}")
    for ent, kinds in cs["summary"].items():
        print(f"  {ent}: " + ", ".join(f"{k} {n}" for k, n in sorted(kinds.items())))
    if changes:
        print(f"Recorded as change set {stamp} in src/data/changes.json")


REF_RE = re.compile(r"\[\[(?:(unit|hero|relic|spell|kw|dealer|item):)?([^\]|]+?)(?:\|[^\]]+)?\]\]")


def _walk_pieces(node, out: set[tuple[str, str]]) -> None:
    """Collect (type, name) pairs from combo/matchup JSON: piece objects plus name lists used by the site."""
    if isinstance(node, dict):
        if "type" in node and "name" in node and isinstance(node["name"], str):
            t = "kw" if node["type"] in ("keyword", "kw") else node["type"]
            out.add((t, node["name"]))
        for k, v in node.items():
            if k in ("enablers", "payoffs", "keyPieces", "bestCoinCards") and isinstance(v, list):
                out.update(("unit", x) for x in v if isinstance(x, str))
            elif k == "heroes" and isinstance(v, list):
                out.update(("hero", x) for x in v if isinstance(x, str))
            elif k == "relics" and isinstance(v, list):
                out.update(("relic", x) for x in v if isinstance(x, str))
            elif k in ("card", "budget") and isinstance(v, str):
                out.add(("unit", v))
            elif k == "name" and "why" in node and isinstance(v, str) and "type" not in node:
                out.add(("unit", v))  # goldenPriorities entries
            else:
                _walk_pieces(v, out)
    elif isinstance(node, list):
        for x in node:
            _walk_pieces(x, out)


def content_refs() -> dict[tuple[str, str], set[str]]:
    """Map (ref type, name) -> files that mention it: guide markdown links AND combo/matchup analysis JSON."""
    refs: dict[tuple[str, str], set[str]] = {}
    for f in sorted(CONTENT.glob("*/*.md")):
        if f.parent.name == "research":
            continue
        for m in REF_RE.finditer(f.read_text()):
            refs.setdefault((m.group(1) or "unit", m.group(2).strip()), set()).add(str(f.relative_to(ROOT)))
    for sub in ("combos", "matchups"):
        for f in sorted((DATA / sub).glob("*.json")) if (DATA / sub).exists() else []:
            found: set[tuple[str, str]] = set()
            _walk_pieces(json.loads(f.read_text()), found)
            for key in found:
                refs.setdefault(key, set()).add(str(f.relative_to(ROOT)))
    return refs


def cmd_impact(args) -> None:
    if not CHANGES.exists():
        sys.exit("No change sets recorded yet (src/data/changes.json missing).")
    sets = json.loads(CHANGES.read_text())
    cs = next((s for s in sets if s["id"] == args.set), None) if args.set else (sets[0] if sets else None)
    if not cs:
        sys.exit("Change set not found.")
    refs = content_refs()
    by_file: dict[str, list[str]] = {}
    dealers_touched: dict[str, int] = {}
    for c in cs["changes"]:
        rt = REF_TYPE.get(c["entity"])
        key = c["id"] if c["entity"] == "dealer" else c["name"]
        # old name matters for renames
        names = {key}
        if "name" in c["fields"]:
            names |= {c["fields"]["name"][0], c["fields"]["name"][1]}
        files = set()
        for n in names:
            files |= refs.get((rt, str(n)), set())
        for f in files:
            by_file.setdefault(f, []).append(f"{c['kind']}: {c['entity']} {c['name']}")
        if c.get("dealer") and c["kind"] not in ("rotation",):
            dealers_touched[c["dealer"]] = dealers_touched.get(c["dealer"], 0) + 1
    print(f"Change set {cs['id']} (from snapshot {cs['from']}): {len(cs['changes'])} changes")
    print("\nGuides and combo/matchup files that mention changed things:")
    if not by_file:
        print("  (none reference a changed name directly)")
    for f, items in sorted(by_file.items(), key=lambda kv: -len(kv[1])):
        print(f"  {f}  ({len(items)})")
        for it in sorted(set(items))[:25]:
            print(f"    - {it}")
    print("\nDealers with changed cards (review their guide even if not referenced):")
    for d, n in sorted(dealers_touched.items(), key=lambda kv: -kv[1]):
        guide = CONTENT / "dealers" / f"{d}.md"
        print(f"  {d}: {n} changes -> {guide.relative_to(ROOT) if guide.exists() else 'NO GUIDE YET (write one)'}"
              f"; combos: {'src/data/combos/' + d + '.json' if (DATA / 'combos' / f'{d}.json').exists() else 'NONE YET'}")


def cmd_list(_args) -> None:
    snaps = sorted(p.name for p in SNAPS.glob("*") if p.is_dir()) if SNAPS.exists() else []
    print("Snapshots:", ", ".join(snaps) or "none")
    sets = json.loads(CHANGES.read_text()) if CHANGES.exists() else []
    for s in sets:
        print(f"Change set {s['id']} from {s['from']}: {len(s['changes'])} changes")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("snapshot").set_defaults(fn=cmd_snapshot)
    d = sub.add_parser("diff")
    d.add_argument("--from", dest="from_dir")
    d.set_defaults(fn=cmd_diff)
    i = sub.add_parser("impact")
    i.add_argument("--set")
    i.set_defaults(fn=cmd_impact)
    sub.add_parser("list").set_defaults(fn=cmd_list)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
