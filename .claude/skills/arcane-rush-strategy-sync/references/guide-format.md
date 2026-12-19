# Guide format and conventions

The site renders `src/content/guides/*.md` (general guides, listed in `order`) and `src/content/dealers/<route>.md` (one per dealer, shown on the dealer's Strategy tab). `src/content/research/*.md` holds raw source notes and is not published.

## Front matter

```markdown
---
title: Thunk — Orc guide
summary: One sentence shown under the title and on index cards.
order: 3
---
```

Don't repeat the title as a `#` heading; the page renders it. Use `##` and `###` for sections; they feed the "On this page" table of contents.

## Links to game objects

Typed wiki-links render as hover previews showing the card art and effect:

`[[unit:Exact Name]]`, `[[hero:Exact Name]]`, `[[relic:Exact Name]]`, `[[spell:Exact Name]]`, `[[item:Exact Name]]`, `[[kw:Keyword]]`, `[[dealer:route]]`, and `[[unit:Exact Name|shown text]]` for custom link text.

Names must match the `name` field in `src/data/{units,heroes,relics,spells,items}.json` exactly. Keywords match case-insensitively; dealers use the `route` field (e.g. `jingle_jack`). Several unit versions share a base name pattern: link the version you actually mean. `python3 -I tools/check_refs.py` verifies every link.

## Dealer guide structure

Keep this section order so all dealer pages read alike:

1. `## Identity & how this faction wins`
2. `## Core keywords`
3. `## Key units by tier`: T1…T5 tables (unit, stats, why it matters). Cover the cards that matter, not every version.
4. `## Engines & build lines`: 2–4 named archetypes with their core pieces.
5. `## Best heroes`: ranked, with reasoning; note the community tier.
6. `## Relics worth taking`: mention seasonal availability.
7. `## Spells`
8. `## Positioning`
9. `## Game plan`: early / mid / late, and Group Stage vs Final Stage.
10. `## Pairing & Jingle Jack runs`
11. `## Counters & weaknesses`
12. `## Common mistakes`
13. `## Sources`

## Writing rules

- Ground every fact in `src/data/*.json` or a cited source. Never invent numbers.
- Label opinions: "community tier: S" versus your own reasoning.
- Original wording. Community guides and arcanerushed.app are sources to cite, not text to paste. Official wiki text may be quoted with attribution.
- End every file with `## Sources` listing the URLs used.
- Stamp time-sensitive claims with the season (see `src/data/seasons.json` for the current season number and dates).
