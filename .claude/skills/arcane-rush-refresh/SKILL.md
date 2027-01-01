---
name: arcane-rush-refresh
description: Pull the latest ARCANE RUSH game data into the arcane-rush-guide site — re-download the official wiki and community planner, rebuild every dataset (units, heroes, relics, spells, dealers, keywords, seasons), fetch new card art, record exactly what changed, and confirm the site still builds. Use this whenever the user wants the guide "up to date", "refreshed", "synced with the game", mentions a new season, patch, update, new dealer, new cards or balance changes, asks "what changed in Arcane Rush", or it's been a while since the data was pulled — even if they don't say "refresh". After it finds real gameplay changes, hand off to the arcane-rush-strategy-sync skill.
---

# Refresh Arcane Rush data

The site's data is generated, never hand-edited: raw sources go into `tools/.cache/`, build scripts turn them into `src/data/*.json`, and the website reads those files. Refreshing means re-running that pipeline **and keeping a record of what changed**, because the follow-up strategy work depends on that record.

Work from the repo root. When the work is finished and the checks pass, commit and push to `main` (the owner's standing instruction), only with the personal GitHub account `Nguyen-Mau-Anh`. First scan the staged files for local absolute paths and private data. Use the project's `.npmrc` (public npm registry), because the global one points at a work registry.

## Steps

1. **Snapshot the current data first.** The diff in step 5 compares against this snapshot. Without it, there is nothing to compare, and the change history is lost.
   ```bash
   python3 -I tools/data_changes.py snapshot
   ```

2. **Re-download sources.**
   ```bash
   npm run sources
   ```
   This fetches the official wiki's JS bundle and statically extracts its data literals, which is safe because no site code runs. It also decodes the community planner's data payload. If it exits with "layout changed", one of the sites restructured. Open the relevant `index.html`, find the new bundle or payload pattern, and fix the regex in `tools/fetch_sources.py`. Don't continue with stale sources and call it a refresh. If it prints "PARTIAL REFRESH", the wiki itself is serving a broken deploy: the script keeps the previous wiki copy and still updates the planner data. You can continue with steps 3-7, but tell the user the wiki half is not refreshed, and re-run later.

3. **Rebuild datasets.**
   ```bash
   npm run data
   ```
   This runs `tools/build/{units,heroes,relics_spells,core,transcriptions}.py` in that order. The last step fills spell and unit text that exists only on card art from `tools/transcriptions/card_text.json`. If the diff later shows new spells or units with `text`/`effect` null, transcribe them: `python3 -I tools/make_transcription_sheets.py <scratch dir>` builds labelled crop sheets. Read them, have a second independent pass compare, and add the entries to `card_text.json` with key `spell:<id>` / `unit:<id>` / `unit:<id>_Gold`, then re-run `npm run data`. If a step crashes, the wiki probably renamed a data block or a field. `tools/.cache/wiki_raw/_SUMMARY.tsv` lists every extracted block with its keys: find the block by its key signature and update the build script. Minified variable names like `He` and `JK` change between wiki deploys, so the scripts should locate blocks by content shape, not by name. Fix them that way if they don't.

4. **Fetch new card art.**
   ```bash
   npm run images
   ```
   Already-downloaded images are skipped, so this only fetches what's new. Then run the slower re-check (about 10 minutes):
   ```bash
   npm run images:recheck
   ```
   It re-downloads everything and prints `changed: <key>` for art that differs. Card art carries the official text, so this finds balance changes that the planner and the wiki data miss. Compare the old image (`git show HEAD:public/img/<key>.webp`) with the new one by eye. Fix transcribed cards in `card_text.json` `entries`; for planner or wiki text that the art contradicts, add an item to its `overrides`. Then re-run `npm run data`. "missing" counts are normal: the wiki references art that it doesn't host. A large jump in `err` means network trouble, so re-run.

5. **Record what changed.**
   ```bash
   python3 -I tools/data_changes.py diff
   python3 -I tools/data_changes.py impact
   ```
   `diff` prepends a change set to `src/data/changes.json`, which the site shows on its "What changed" page. It also writes a readable report to `tools/.cache/reports/<stamp>.md`. `impact` lists which guides reference each changed card, hero or relic, and which dealers had changes.

6. **Check links, combos and the build.**
   ```bash
   python3 -I tools/check_refs.py
   python3 -I tools/check_combos.py
   python3 -I tools/check_builds.py   # the My builds page
   npm run build
   ```
   `check_combos.py` fails when a combo or loadout names a card that no longer exists or moved dealers. That's expected after real changes and is fixed in the strategy-sync step; report the count.
   Unresolved `[[type:Name]]` links usually mean a card was renamed or removed. For an obvious rename (the checker suggests a close match), fix the link directly. If the card was removed, leave it for the strategy-sync step: the surrounding advice probably needs rewriting too, not just the link.

7. **Sanity-check the numbers.** Compare record counts with the previous snapshot (`ls tools/.cache/snapshots/`). Hundreds of units vanishing, or every effect text turning null, means the pipeline broke, not that the game changed. Investigate before reporting.

## Report back

Tell the user, briefly:
- The source versions fetched (wiki bundle name, planner data hash) and the date.
- A change summary from the diff, grouped by kind (new / removed / buffed / nerfed / reworked / rotation), naming the notable cards.
- Which guides and dealers are affected (from `impact`), and the count of unresolved links.
- Whether `npm run build` passed.
- If there are gameplay changes (anything besides rotation and metadata), recommend running the **arcane-rush-strategy-sync** skill next, or start it yourself if the user asked for a full update.

If the diff is empty, say the data is already current and stop. Don't touch the guides.

## Files

- `tools/fetch_sources.py`: downloads sources into `tools/.cache/`.
- `tools/extract_wiki.mjs`: AST-based literal extractor (needs devDependencies `acorn` and `acorn-walk`).
- `tools/build_data.py` and `tools/build/*.py`: dataset builders.
- `tools/download_images.py`: art to WebP in `public/img/`, with `_manifest.json`.
- `tools/data_changes.py`: snapshot, diff, impact and list commands.
- `tools/check_refs.py`: link checker for `src/content/{guides,dealers}/*.md`.
