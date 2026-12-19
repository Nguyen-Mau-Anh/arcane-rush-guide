# How changes shift strategy

Heuristics for turning a data diff into guide edits. These are starting points for judgment, not rules: check the actual numbers and effect text every time.

## Contents
- Unit changes
- Hero changes
- Relic and spell changes
- Pool and dealer changes
- Keyword changes
- What usually does NOT need a guide edit

## Unit changes

| Change | Typical strategy impact | Guide edit |
|---|---|---|
| Stat buff on a carry or scaling unit (T4–T5, or anything named in an engine) | Archetype gets stronger; tier can rise | Update the stats in the key-units table; reconsider the archetype ranking and the dealer's tier |
| Stat buff on a T1–T2 unit | Early-game tempo improves; matters for the Group Stage, where points come from wins | Mention it in the early-game plan if it changes what you buy on turns 1–3 |
| Stat nerf | Usually a small shift unless the unit was the engine's core | Fix the numbers; if it was core, re-check whether the engine still beats alternatives |
| **Golden** stat or effect change only | Matters for late game and tripling decisions | Update the golden column and late-game advice |
| Effect text rework | Can invalidate an archetype completely, or create one | Re-read the new text closely and rewrite the engine section from scratch rather than patching it |
| Keyword added or removed on a unit (Taunt, Barrier, Rage, Overwhelm…) | Positioning and matchups change | Update the positioning section and the counters |
| New version (new family member, e.g. `SK_1_2_6`) | Collection or loadout choice: is the new version better than the old? | Add it to the loadout advice; compare it against the existing versions |
| Unit removed from the pool (`inPool` true → false) | Anything built on it is dead this season | Remove the recommendations or mark them "not in current pool"; find the replacement |
| `communityTier` moved | Signal only, not proof | Use it to prioritise what to re-examine; don't copy it as a verdict |

**Rough tier-move threshold:** when a change alters a key unit's damage or health by ~20% or more, or changes when its effect triggers (Start of Combat vs Attack, for example), re-judge the dealer's tier. Smaller stat changes rarely move a tier on their own.

## Hero changes

- **Ability text rework:** treat it like a new hero. Re-rank it within its dealer's "Best heroes" list.
- **`goldCost` change (active abilities):** cost is tempo. Even a 1-coin change shifts when you can afford to use the ability in early turns.
- **Passive to Active, or the reverse:** the play pattern changes completely, so rewrite the advice on how to use it.
- **New hero for a dealer:** evaluate it against the current top pick. Say plainly whether it replaces that pick.

## Relic and spell changes

- **Rotation changes** (`rotations`, new month in `seasons.json`) decide which relics each dealer offers *this season*. A dealer whose rotation adds a strong scaling relic can jump a tier for the month. Note it in that dealer's "Relics worth taking" section with the season dates, and in the tier list's "this season" notes.
- **Relic level text changed:** fix the quoted effect. If the max level changed, re-judge whether the relic is worth taking early.
- **Spell rotations** change weekly. Don't build guide advice around a single week's spell. Mention rotation-dependent spells as "when available".

## Pool and dealer changes

- **New dealer:** write `src/content/dealers/<route>.md` in the standard format (`guide-format.md`). Add the dealer to the tier list and to "pairing" advice for existing dealers where relevant. Jingle Jack runs draw 3 of your 7 factions, so pairing advice matters.
- **Dealer pool size or tier distribution changed:** re-check the "Key units by tier" tables.

## Keyword changes

A keyword definition change (`keywords.json` text) can ripple through many guides. Search all of `src/content/` for `[[kw:Name]]` and for the plain word, then re-check each claim about how the keyword works. Also update `src/content/guides/glossary.md`.

## What usually does NOT need a guide edit

- Image, slug or label-only changes, and `changed` entries limited to metadata.
- Changes to cards that no guide mentions and that are tier 1–3 commons outside any engine. The data pages cover them automatically.
- Weekly spell rotation churn, beyond the season summary.

When in doubt, prefer a small accurate edit over a sweeping rewrite.
