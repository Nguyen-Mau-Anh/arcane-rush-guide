# Arcane Rush Field Guide

An unofficial fan guide to **ARCANE RUSH: Auto Battler** (Gear Games): every dealer, unit, hero, relic, spell and keyword, plus strategy guides for each faction and the game as a whole.

Built with Vite 8, React 19, TypeScript and React Router 7. Static output, ready for Vercel.

## Run it

```bash
npm install          # uses the project .npmrc (public npm registry)
npm run dev          # http://localhost:5173 and on your LAN (binds 0.0.0.0)
npm run build        # typecheck + production build into dist/
npm run preview      # serve dist/ on :4173
```

## How it's organised

| Path | What |
|---|---|
| `src/data/*.json` | Generated game data. Never edit by hand; rebuild it instead. |
| `src/content/guides/*.md` | General strategy guides (front matter `title`, `summary`, `order`). |
| `src/content/dealers/<route>.md` | One strategy guide per dealer. |
| `src/content/research/*.md` | Source notes for writers (not published). |
| `public/img/` | Card, hero, relic and dealer art, converted to WebP (`_manifest.json` lists them). |
| `tools/` | Data pipeline: fetch sources, extract, build, download images, diff, link-check. |
| `.claude/skills/` | Claude Code skills that keep the guide current (see below). |

Guides link game objects with `[[unit:Name]]`, `[[hero:Name]]`, `[[relic:Name]]`, `[[spell:Name]]`, `[[kw:Keyword]]` and `[[dealer:route]]`. These render as hover previews with the card art. Some names belong to more than one card (34 relic names, the two "Astrid" heroes, "Toxic Trap", "Augment Spell"); pin the right one with its id, e.g. `[[relic:Mithril Mead#Relic_SK_10_1]]` or `[[hero:Astrid#Commander_SK_17_28|Astrid]]`. `tools/check_refs.py` fails on an ambiguous name without an id.

## Keeping it up to date

The game changes every season. Two project skills automate the work in Claude Code:

- **`arcane-rush-refresh`**: snapshot the data, re-download sources, rebuild datasets, fetch new art, record a diff (shown on the site's "What changed" page) and check the build. Ask Claude something like "refresh the Arcane Rush data".
- **`arcane-rush-strategy-sync`**: turn that diff into guide edits (tier lists, dealer guides, patch history), then fact-check them. Ask something like "map the latest changes to the strategy guides".

Or run the pipeline by hand:

```bash
python3 -I tools/data_changes.py snapshot   # before refreshing
npm run refresh                             # sources + data + images
python3 -I tools/data_changes.py diff       # record what changed
python3 -I tools/data_changes.py impact     # which guides are affected
python3 -I tools/check_refs.py              # every [[link]] still resolves
```

## Deploying to Vercel

`vercel.json` sets the build command and SPA rewrites, and adds long cache headers for images. Import the repository in Vercel (framework: Vite) or run `vercel` from this folder. The image folder is about 100 MB. If that's too much for your plan, lower the WebP width or quality in `tools/download_images.py` and re-run `npm run images`.

## Sources and credits

Game data and art: the [official Arcane Rush wiki](https://wiki.arcanerush.geargames.com) by Gear Games. Card effect text and community tiers: [Arcane Rushed](https://arcanerushed.app). Strategy guides cite their sources. ARCANE RUSH and all related names, art and game text belong to Gear Games; this project is not affiliated with them.
