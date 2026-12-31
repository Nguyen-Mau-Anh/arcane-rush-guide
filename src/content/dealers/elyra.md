---
title: Elyra — Arcanist guide
summary: How Elyra's Arcanists turn Focus Spells into board-wide stats, which of the 20 unit slots to equip for each line (spell-count, Arcane Surge, Piercing, Astral Zephyr), and how to manage a hand that refills with fading spells every turn.
order: 14
---

[[dealer:elyra]] is the Arcanist dealer (shop id `SK_17`). She is the second dealer added after the overhaul: her first 100 Arcanist cards are timestamped 2026-11-01, the start of Season 8, "The Arcanists", and 3 more followed on 2026-12-18.

Her loadout has the standard 20 slots (3 at Tier 1, 4 each at Tiers 2–4, 5 at Tier 5) with 103 collectible cards. She also has 31 heroes, all with ids `Commander_SK_17_*`, and 35 **Focus Spells**: one for each card with Focus.

> **One card per slot, and the rarity order is mostly reversed.** You equip one card per slot (official FAQ: "20 units, each with 5+ unique cards"). In most of Elyra's slots, version 1 is a Legendary and the last version the lowest rarity, the opposite of older dealers. The Talos and Zephyr slots run the other way (Rare first, Legendaries last). [[unit:Spellweaver Beatrix]] and [[unit:Radiant Beatrix]] share the Beatrix slot, so you can't run both.

## Identity & how this faction wins

Arcanists are a spell engine.

- **[[kw:Focus]]**: "Get my Focus Spell with Fading when you play me and at the start of each turn." Each Focus unit gives you its spell when played, and again **every turn** while it is on the board. The spell's effect is the "Focus:" text on the unit.
- **Fading** means the spell is discarded if it's still in your hand at the end of the turn (official [[kw:Fading]] text). Focus Spells are cast-it-or-lose-it.
- **[[kw:Channel (X)]]**: "When you cast X Focus, Keyword or Coin spells, do something." Coin Spells and keyword spells from other factions count too.
- **Spell-count payoffs** count casts "this turn" or "this game". [[unit:Harmonic Astrolabe]] counts **unique** Focus Spells, so a varied set of Focus units beats five copies of one.
- **Recasters** cast your spells again for free: Spires, Fizzlewick and [[unit:Invincible Cartomancer]].

**Win condition:** keep several Focus units on board, cast every spell each turn, and convert the cast count into permanent stats through Spellweaver Beatrix, Harmonic Astrolabe, Core-Crystal Astrolabe or Moonlit Strix.

**Meta status (community):**

- Take On The Moon said Season 8 Arcanists "turned the meta upside down".
- Vyper's first Arcanist build (2026-11-01) uses only Epic cards, so the faction is playable before you own Legendaries.
- The 2026-11-30 balance update changed Arcanists. The individual changes have not been published in a form we could collect, and our effect text predates the update (community data synced 2026-10-01), so every Arcanist card page on this site carries a "Check in game" note.

## Core keywords

| Keyword | Official text | Elyra use |
|---|---|---|
| [[kw:Focus]] | Get my Focus Spell with Fading when you play me and at the start of each turn. | The engine. Seven slots carry Focus: Scribe, Herbalist, Magister, Spellwhip, Conjurer, Talos and Zephyr. |
| [[kw:Channel (X)]] | When you cast X Focus, Keyword or Coin spells, do something. | Used by the Potioneers, Ramping Auraweaver, most Spires, the Strixes, [[unit:Midnight-Spark Astrolabe]], [[unit:Jingle-Globe Astrolabe]], the Beatrix Ongoing cards and the Zephyrs. |
| [[kw:Fading]] | This unit is automatically discarded if it is in your hand at the end of your turn. | Applies to Focus Spells. Unused spells are lost at End Turn. |
| [[kw:Piercing]] | When attacking, this unit deals its damage to enemies in its target's column. | One attack hits the front unit and the one behind it. On Strix, Talos and Lightweaver Ambrose. |
| [[kw:Mend]] | If this unit's HP is below half, remove its negative status effects, then restore its HP to full and remove Mend. | One full heal. From [[unit:Monolithic Talos]], [[unit:Tempestuous Strix]] and the [[relic:Rune Pouch]] relic. |
| [[kw:Multistrike]] | This unit attacks twice. | On [[unit:Warped Timebender]] and [[unit:Lightweaver Ambrose]]. [[unit:Attack-Mode Talos]]'s spell grants it. |
| [[kw:Start Turn]] / [[kw:End Turn]] | Something happens at the start or end of your turn. | Cosmic Astrolabe, Fizzlewick and Harmonic Astrolabe pay off at turn boundaries. |

## Key units by tier

Stats are the slot's base DMG/HP, doubled when golden. "Comm." is the arcanerushed.app community grade, an opinion, not official. Card text comes from arcanerushed.app community data (Elyra cards are not in the older arcanerushbook 2.11.10 catalogue), with Focus Spell text transcribed from official card art. The 30 Nov balance update may have changed numbers.

### Tier 1 (3 slots)

| Unit | Stats | Comm. | Why it matters |
|---|---|---|---|
| [[unit:Draconic Scribe]] | 1/2 | B | Focus: give a unit stats equal to your Shop Tier. Permanent if cast in the shop, and it grows as you level. |
| [[unit:Falconer Neophyte]] | 2/3 | B | Gains +2/+1 every time you cast a Focus Spell. An early cast counter on a body. |
| [[unit:Nocturnal Bubo]] | 3/2 | B | Play and Death: get a Coin Spell. Coin Spells count for Channel. |
| [[unit:Sage Bubo]] | 3/2 | B | End Turn: your next Refresh and upgrade each cost 1 less. Economy. |
| [[unit:Gleaming Neophyte]] | 2/3 | C | Sell: get a random Focus Spell of your Tier, and allies get +1/+1. |

### Tier 2 (4 slots)

| Unit | Stats | Comm. | Why it matters |
|---|---|---|---|
| [[unit:Lotus-Cutting Herbalist]] | 1/4 | A | Focus: your units get +2 DMG. No duration is printed, so it is permanent when cast in the shop, every turn. |
| [[unit:Surging Magister]] | 2/1 | A | Its Focus Spell is [[spell:Arcane Surge]]: a unit gets +2/+2 until next turn, **and every cast improves Arcane Surge by +4/+4 everywhere**. |
| [[unit:Synchronized Magister]] | 2/1 | B | Focus: give a unit +3/+3. Simple, permanent single-target growth. |
| [[unit:Invincible Cartomancer]] | 2/4 | B | "The first time you cast a Focus Spell on me, I recast it." The text does not say whether this resets each turn, so test it in game. |
| [[unit:Wall-Breaking Cartomancer]] | 2/4 | B | Play and Sell: get a random Focus Spell from any Tier, including above yours. |
| [[unit:Elixir-Master Potioneer]] | 3/1 | B | Channel(1): your units get +3 HP. |
| [[unit:Experimental Potioneer]] | 3/1 | B | Channel(1): it and an ally get +2/+2. |

### Tier 3 (4 slots)

| Unit | Stats | Comm. | Why it matters |
|---|---|---|---|
| [[unit:Relentless Spellwhip]] | 4/1 | A | Focus: your units get +5/+5 until next turn, kept permanently by those that survive combat. |
| [[unit:Steadfast Auraweaver]] | 4/3 | A | Kickstart: it and the ally in front of it get +5/+5 per Focus Spell cast **this game**. Scales hard late. |
| [[unit:Warped Timebender]] | 5/4 | A | Multistrike. Attack: get a random Focus Spell and cast a copy on an Arcanist ally. Casts happen in combat too. |
| [[unit:Concentric Trio]] | 4/2 | B | When a Focus unit appears in the Shop, you get its Focus Spell (3 uses). Free spells while you refresh. |
| [[unit:Unbreakable Trio]] | 4/2 | B | Selling a unit gives a random Focus Spell (3 uses). |
| [[unit:Ascending Spellwhip]] | 4/1 | B | Focus: a chosen Arcanist absorbs the strongest unit in the Shop. |
| [[unit:Muffled Auraweaver]] | 4/3 | B | Kickstart: a random ally gets +5/+5 per Focus Spell cast this game. |
| [[unit:Starlight-Hour Timebender]] | 5/4 | C | Hurt: get a Focus Spell you don't already hold, with no use limit. New on 18 Dec 2026. It has to take damage and shares Warped Timebender's slot, so Warped stays the pick. |

### Tier 4 (4 slots)

| Unit | Stats | Comm. | Why it matters |
|---|---|---|---|
| [[unit:Harmonic Astrolabe]] | 7/7 | S | End Turn: your units get +10/+10, repeated for each **unique** Focus Spell cast this turn. The faction's best Tier 4. |
| [[unit:Core-Crystal Astrolabe]] | 7/7 | A | Each Focus Spell you cast on a unit also gives it +10/+10 permanently. |
| [[unit:Cosmic Astrolabe]] | 7/7 | A | Start Turn: it and the ally to its left get +6/+12 per Focus Spell you cast last turn. |
| [[unit:Midnight-Spark Astrolabe]] | 7/7 | B | End Turn: for each unique Focus Spell cast this turn, an ally gets +2/+2 and a random keyword until next turn. Channel(2) improves the stats by +2/+2 everywhere. New on 18 Dec 2026. It buffs one ally per spell, while Harmonic buffs the whole board, so Harmonic stays the default. [[unit:Jingle-Globe Astrolabe]] is the Epic version without keywords. |
| [[unit:Transcendent Spire]] | 3/7 | A | Focus Spells you get at Start Turn are cast immediately on Arcanist allies **in its row**. Free casts that don't need your attention. |
| [[unit:Moonlit Strix]] | 6/9 | A | Piercing. Channel(1): +12/+6 permanently. |
| [[unit:Tempestuous Strix]] | 6/9 | A | Has +8/+16 per Focus Spell cast this game. Channel(1) gives it Revive, Mend or Taunt until next turn. |
| [[unit:Warded Spire]] | 3/7 | B | Channel(1): recast the spell onto a random Arcanist ally (3 uses). |
| [[unit:Surging Spire]] | 3/7 | B | Hurt: cast Arcane Surge on 2 allies (4 uses). |
| [[unit:Illuminated Conjurer]] | 5/3 | B | Focus: get a different Arcanist. Card advantage every turn. |

### Tier 5 (5 slots)

| Unit | Stats | Comm. | Why it matters |
|---|---|---|---|
| [[unit:Spellweaver Beatrix]] | 4/4 | S | Kickstart **and** Attack: your units get +6/+6 permanently per Focus Spell cast this turn. Check its (Cast: N) counter before you end the turn. |
| [[unit:Astral Zephyr]] | 8/8 | S | Focus: an Arcanist gets +10/+10 and "Kickstart: summon an exact copy of me" until next turn. An exact copy keeps every buff, so it duplicates your carry each combat. |
| [[unit:Radiant Beatrix]] | 4/4 | A | End Turn: units in its row get +10/+10, repeated per Focus Spell cast this turn. |
| [[unit:Supreme Beatrix]] | 4/4 | A | Whenever you add a card, allies get +1/+2. Channel(3) improves this. |
| [[unit:Starbound Zephyr]] | 8/8 | A | Focus: a unit gets +12/+12, repeated for each Focus Spell cast this turn. Cast it last. |
| [[unit:Feather-Storm Zephyr]] | 8/8 | A | Focus gives your units "Kickstart: gain +2/+2". Channel(1) improves this by +2/+2 everywhere. |
| [[unit:Archmagus Fizzlewick]] | 6/9 | A | Taunt. End Turn: recast each unique Focus Spell cast this turn on your strongest Arcanist. |
| [[unit:Recursive Fizzlewick]] | 6/9 | A | End Turn: recast the last Focus Spell you cast this turn onto itself 3 times. |
| [[unit:Surging Fizzlewick]] | 6/9 | A | Kickstart: cast Arcane Surge on your units, twice when golden. |
| [[unit:Seeker Ambrose]] | 10/10 | A | Kickstart: double its stats, then give its DMG to your weakest unit. |
| [[unit:Lightweaver Ambrose]] | 10/10 | A | Multistrike, Piercing. Attack: double its DMG. |
| [[unit:Titanic Talos]] | 5/5 | A | Piercing. Focus: give a unit Piercing and "Kickstart: double my DMG" until next turn. |
| [[unit:Attack-Mode Talos]] | 5/5 | A | Focus: give a unit Multistrike until next turn. Attack: it gains your strongest unit's DMG. |

## Engines & build lines

arcanerushed.app describes one Focus engine with sub-themes (spell payoffs, Piercing lane, row buffs, front-line control). The four lines below are my own split, based on which slots each one needs. ⚠ marks slot clashes.

### 1. Spell-count engine (the default)

- **Core cards:**
  - Focus units with **different** spells: [[unit:Lotus-Cutting Herbalist]], [[unit:Synchronized Magister]], [[unit:Draconic Scribe]], [[unit:Relentless Spellwhip]]
  - [[unit:Harmonic Astrolabe]]
  - [[unit:Spellweaver Beatrix]]
  - [[unit:Falconer Neophyte]]
- **Extra spell sources:**
  - [[unit:Concentric Trio]]
  - [[unit:Wall-Breaking Cartomancer]]
  - [[unit:Illuminated Conjurer]]
  - The [[relic:Beatrix's Decree]] relic
- **Why it works:** with four Focus units you start each turn with four spells, and Harmonic Astrolabe pays +10/+10 to every unit per unique spell. Spellweaver Beatrix turns the same cast count into permanent stats in combat.
- ⚠ Harmonic Astrolabe excludes Core-Crystal Astrolabe and Cosmic Astrolabe. Spellweaver Beatrix excludes Radiant Beatrix and Supreme Beatrix.

### 2. Arcane Surge

- **Core cards:**
  - [[unit:Surging Magister]], whose Focus Spell is [[spell:Arcane Surge]]
  - [[unit:Surging Spire]]
  - [[unit:Surging Fizzlewick]]
  - [[unit:Invincible Cartomancer]]
- **Why it works:** each Arcane Surge cast improves Arcane Surge "everywhere", so every later Surge, including the ones Surging Spire and Surging Fizzlewick cast in combat, is bigger. The line builds one spell into a scaling team buff.
- **My analysis:** whether recasts count toward the improvement isn't stated in our data. Watch the number on the spell.
- ⚠ Uses the Magister, Spire and Fizzlewick slots, so it gives up Transcendent Spire and Archmagus Fizzlewick.

### 3. Piercing lane (Strix and Ambrose)

- **Core cards:**
  - [[unit:Moonlit Strix]]
  - [[unit:Tempestuous Strix]] (same slot as Moonlit Strix, so pick one)
  - [[unit:Lightweaver Ambrose]]
  - [[unit:Titanic Talos]]
  - [[unit:Experimental Potioneer]] or [[unit:Elixir-Master Potioneer]] (same Potioneer slot, so pick one)
  - Hero [[hero:Dean Crystallos]]
- **Why it works:** Piercing hits the target and the enemy behind it in the same column. Channel stats on Moonlit Strix are permanent, so a Piercing Strix that has been fed a dozen casts kills two units per swing.
- ⚠ Lightweaver Ambrose shares a slot with Seeker Ambrose.

### 4. Astral Zephyr carry

- **Core cards:**
  - [[unit:Astral Zephyr]]
  - [[unit:Core-Crystal Astrolabe]]
  - [[unit:Seeker Ambrose]]
  - [[unit:Archmagus Fizzlewick]]
  - [[unit:Transcendent Spire]]
- **Why it works:** build one Arcanist carry with Core-Crystal's +10/+10 per cast and Fizzlewick's End Turn recasts. Astral Zephyr's spell then makes that carry summon an exact copy of itself at Kickstart. Seeker Ambrose doubles its own stats and passes its DMG to your weakest unit, which can make a token or the copy a second threat.
- ⚠ Core-Crystal Astrolabe takes Harmonic Astrolabe's slot.

## Best heroes

Exactly 5 heroes must be equipped per dealer, and only heroes of the run's 3 active faction dealers are offered (official Overhaul FAQ). Community tiers come from arcanerushed.app (opinion, not official).

| Rank | Hero | Rarity / type | Community tier | Why |
|---|---|---|---|---|
| 1 | [[hero:Sir Hoots]] | Legendary, Passive | A | Whenever you cast a spell or add a card, your units get +1/+1. Every Focus Spell becomes a team buff. |
| 2 | [[hero:Mentor Hans]] | Epic, Passive | A | End Turn: cast a random Focus Spell. A free cast for Channel and the counters. |
| 3 | [[hero:Astrid#Commander_SK_17_28]] | Legendary, Passive | A | Start Turn: get a random Focus Spell. This is Elyra's Legendary Astrid. A different Common hero with the same name belongs to Gorm. |
| 4 | [[hero:Professor Cogglethorp]] | Legendary, Passive | B | After you add 3 cards, gain 2 Coins (3 uses). If Focus Spells count as added cards, as the wording suggests, it triggers quickly (my reading; not confirmed). |
| 5 | [[hero:Dean Crystallos]] | Legendary, Passive | B | Kickstart: your 2 front-left units get Piercing. Turns any two front units into lane-clearers. |
| 6 | [[hero:Lily]] | Rare, Active (1 Coin) | B | Get a random Focus Spell. One more unique spell for Harmonic Astrolabe. |
| 7 | [[hero:Owlbert]] | Epic, Passive | B | End Turn: front row +3 DMG, back row +3 HP. Fits boards that already sort units by row (my analysis). |
| 8 | [[hero:Beakachu]] | Rare, Passive | B | Start Turn: get a Coin. Plain economy. |

**Fallback picks:** if you lack Legendaries, [[hero:Reina]] (Common: +1 DMG to a random ally per spell cast) and [[hero:Britta Brighteyes]] (Rare: Channel(1) buffs units in the Shop) still fit the plan.

## Relics worth taking

Elyra has only four relics, all dealer-exclusive. The same four have been offered in both of her months so far (November and December 2026), at EPIC level.

| Shop tier | Relic | Official text | Take it when |
|---|---|---|---|
| 2 | [[relic:Beatrix's Decree]] | The first time you buy a unit each turn, get a random Focus Spell. | Almost always: one extra spell every turn for the rest of the run. |
| 3 | [[relic:Phantom Quill]] | After you cast a spell, give a random ally +1/+2. | Spell-count boards with 4+ casts a turn. |
| 4 | [[relic:Tome of Wisdom]] | Start Turn: get an Arcanist with a Focus ability (4 uses). | When you still need Focus units. It also adds new unique spells for Harmonic Astrolabe. |
| 5 | [[relic:Rune Pouch]] | Kickstart: give Mend to 3 allies. | Defensive. Mend fully heals once and should clear negative statuses, though the keyword text does not list which ones count. |

When an Arcanist run also has another dealer active, compare these against that dealer's relic at the same tier.

## Spells

- **Focus Spells (35):** one per Focus card, named "<card>'s Focus Spell", except [[spell:Arcane Surge]] from Surging Magister. Their effect is the "Focus:" text on the parent unit. The official wiki shows spell text only inside card images; our data has all 35 transcribed from that art. They have Fading.
- **Coin and keyword spells also count for Channel:**
  - Elyra's own [[unit:Nocturnal Bubo]] and [[unit:Slumbering Bubo]]
  - Other dealers: [[unit:Inebriated Minstrel]] (Barmund), [[unit:Doubletime Battle Caster]] (Jingle Jack), [[unit:Hatchling Doubler]] (Gulfang), [[unit:Menacing Carp Diem]] (Tuck), [[unit:Zombie Taxman]] (Mortimer)
- **Dealer spells** are a different thing from Focus, Coin and keyword spells. The official Spells entry: "Spells are used in both Clan War and Gauntlet. All players share a pool of 18 spells, which changes each season." The official Clan War guide: "You can use Dealer Spells during Prep Runs; 1 Spell draw every other turn for up to 6 Spells total." So dealer spells are **not part of standard ranked runs**; they only appear in Clan War Prep Runs and Gauntlet. Focus, Coin and keyword spells come from your cards, so they appear in every run. The official rotation data shows the dealer-spell pool has changed weekly since June 2026. All 167 dealer spells have effect text on our [Spells](/spells) page, transcribed from the official card art (card-art transcription).

**Hand management:** the hand holds 6 cards, including spells, and a card that arrives when it is full is destroyed. With 3–4 Focus units plus Astrid or Beatrix's Decree, you can fill your hand at Start Turn. Cast spells before you buy units, or the units you buy have nowhere to go.

## Positioning

The board has two rows: slots 1–3 in front, 4–6 behind. Columns pair slots 1/4, 2/5 and 3/6. Units act in slot order 1→6.

- **Piercing units (Strix, Talos, Lightweaver Ambrose) hit a whole column.** Against a full enemy board, every target has a unit behind it, so Piercing almost always hits two.
- **Dean Crystallos gives Piercing to your front-left two units.** Put your highest-DMG front units in slots 1 and 2.
- **Row buffs:**
  - Radiant Beatrix buffs its own row.
  - Transcendent Spire casts only on Arcanist allies in its row.
  - Owlbert gives DMG to the front row and HP to the back.
  - Stack each payoff and its targets in the same row.
- **Directional buffs:**
  - Steadfast Auraweaver buffs "the ally in front of me": put it in slots 4–6 behind your carry.
  - Cosmic Astrolabe buffs "the ally to my left".
- **Front line:** [[unit:Archmagus Fizzlewick]], [[unit:Monolithic Talos]] and [[unit:Binder Ambrose]] have Taunt. Many cheap Arcanists have 1–2 HP (Spellwhips 4/1, Magisters 2/1), so keep them shielded in the back once they have done their job in the shop.
- **Seeker and August Ambrose** pass their DMG to your **weakest** unit. Make sure that unit can use it, for example a Multistrike or Piercing unit, not a 1-HP token that dies first.

## Game plan

### Early (Tier 1–2)

- Get two Focus units with different spells: Draconic Scribe plus Lotus-Cutting Herbalist or Surging Magister.
- Add Bubo for economy.
- Cast every spell every turn. Spells you don't cast fade, and casts "this game" are what scale Auraweaver and Tempestuous Strix later.

### Mid (Tier 3–4)

- Relentless Spellwhip and Steadfast Auraweaver hold the board.
- Harmonic Astrolabe is the priority Tier 4 pick.
- A Spire turns Start Turn spells into free casts.
- Take Beatrix's Decree at Tier 2 and Tome of Wisdom at Tier 4.

### Late (Tier 5)

- Spellweaver Beatrix or Astral Zephyr, depending on your loadout.
- Play the Zephyr or Starbound spell **last** in the turn so it counts every earlier cast.

### Group Stage vs Final Stage

- **Group Stage (points):** Arcanist boards are fragile until about Tier 3, then scale every turn. Spend early turns on economy (Sage Bubo, Cogglethorp) and Focus units rather than tempo.
- **Final Stage (Hearts; draws are safe):** at this point you have the most casts "this game". Tempestuous Strix and the Auraweavers peak here. Rune Pouch's Mend helps survive opponents built to burst.

## Pairing & Jingle Jack runs

- **Many Elyra payoffs hit any faction:**
  - Lotus-Cutting Herbalist and Relentless Spellwhip ("your units")
  - Harmonic Astrolabe ("your units")
  - Spellweaver Beatrix ("your units")
  - Sir Hoots
  This makes Elyra a strong partner for any faction's carries.
- **Some effects need Arcanist targets:** Spire recasts, Timebender casts, Astral Zephyr, Fizzlewick ("strongest Arcanist") and Ascending Spellwhip. A diluted board weakens these.
- **Channel partners:**
  - [[dealer:barmund]] (Inebriated Minstrel's Taunt keyword spell)
  - [[dealer:gulfang]] (Hatchling Doubler's Coin Spells)
  - [[dealer:mortimer]] (Zombie Taxman)
  - [[dealer:tuck]] (Menacing Carp Diem)
- **Jingle Jack:** [[unit:Doubletime Battle Caster]] adds Taunt keyword spells for Channel. [[unit:Sovereign Shakka]] rewards the mixed board that a 3-faction run gives you.

## Counters & weaknesses

- **Low base HP.** Spellwhips, Magisters and Potioneers die to any ping or Piercing.
- **"Until next turn" buffs.** Herbalist variants, Spellwhip Charmer and Arcane Surge reset. Lean on permanent sources (Lotus-Cutting Herbalist, Core-Crystal Astrolabe, Moonlit Strix, Spellweaver Beatrix).
- **Single-carry lines** (Astral Zephyr, Seeker Ambrose) lose to "destroy" and copy effects such as [[unit:Deadly Joke]], or to giving the carry Cursed ([[unit:Bloodiest Mary]]).
- **Action-heavy turns.** The plan needs many shop actions and a free hand slot. A full hand of Fading spells and no Coins is a wasted turn.

## Common mistakes

- **Equipping by rarity alone.** Elyra's slots have several Legendaries each with different roles. Card Quick Equip picks the rarest card and, among equals, keeps whatever is already equipped. Choose Harmonic, Core-Crystal or Cosmic Astrolabe, and Spellweaver, Radiant or Supreme Beatrix, by line.
- **Casting the scaler first.** Starbound Zephyr and Harmonic Astrolabe count casts this turn. Cast the small spells first.
- **Duplicating the same Focus unit.** Harmonic Astrolabe and Archmagus Fizzlewick count **unique** spells.
- **Letting spells fade.** Every uncast Focus Spell is lost at End Turn, along with its Channel and counter value.
- **Over-filling the hand** so Start Turn spells or bought units are destroyed.

## Sources

- Official wiki, Elyra dealer page (units, heroes, relic rotations): https://wiki.arcanerush.geargames.com/dealer/elyra
- Official wiki, Keywords (Focus, Channel, Fading, Piercing, Mend): https://wiki.arcanerush.geargames.com/tips&tricks/keywords
- Official wiki, Beginner guide (hand size, golden, phases): https://wiki.arcanerush.geargames.com/guide/beginner
- Official wiki, Overhaul FAQ: https://wiki.arcanerush.geargames.com/guide/overhaul-faq
- arcanerushed.app Elyra page (community card text, grades, positioning, hero tiers): https://arcanerushed.app/dealers/elyra
- arcanerushed.app (rules): https://arcanerushed.app/
- arcanerushbook (card catalogue version, for the 2.11.10 sync note): https://arcanerushbook.vercel.app/
- Vyper, "Easiest Arcanist Build, Only Epics": https://www.youtube.com/watch?v=iGP3o5aHTzE
- Take On The Moon, tier list Nov 2026: https://www.youtube.com/watch?v=fE0CEq_EVdI
- Official Spells entry (pool of 18, Clan War and Gauntlet): https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Spells
- Card-art transcriptions (spells, Traps, Modules, Treasures, Paragons, Guardians): read off the official card images at https://wiki.arcanerush.geargames.com
