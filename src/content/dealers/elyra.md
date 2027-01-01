---
title: Elyra — Arcanist guide
summary: How Elyra's Arcanists turn Focus Spells into board-wide stats, which of the 20 unit slots to equip for each line (spell-count, Arcane Surge, Piercing, Astral Zephyr), and how to manage a hand that refills with fading spells every turn.
order: 14
---

[[dealer:elyra]] is the Arcanist dealer (shop id `SK_17`). She is the second dealer added after the overhaul: her first 100 Arcanist cards are timestamped 2026-11-01, the start of Season 8, "The Arcanists", 3 more followed on 2026-12-18, and 10 more (plus the hero [[hero:Bench Boss V]]) arrived with Season 10, "Power Play", in January 2027.

Her loadout has the standard 20 slots (3 at Tier 1, 4 each at Tiers 2–4, 5 at Tier 5) with 113 collectible cards. She also has 32 heroes, all with ids `Commander_SK_17_*`, and 40 **Focus Spells**: one for each card with Focus.

> **One card per slot, and the rarity order is mostly reversed.** You equip one card per slot (official FAQ: "20 units, each with 5+ unique cards"). In most of Elyra's slots, version 1 is a Legendary and the last version the lowest rarity, the opposite of older dealers. The Talos and Zephyr slots run the other way (Rare first, Legendaries last). The newest versions sit at the end of each slot whatever their rarity. [[unit:Spellweaver Beatrix]] and [[unit:Captain Beatrix]] share the Beatrix slot, so you can't run both.

## Identity & how this faction wins

Arcanists are a spell engine.

- **[[kw:Focus]]**: "Get my Focus Spell with Fading when you play me and at the start of each turn." Each Focus unit gives you its spell when played, and again **every turn** while it is on the board. The spell's effect is the "Focus:" text on the unit.
- **Fading** means the spell is discarded if it's still in your hand at the end of the turn (official [[kw:Fading]] text). Focus Spells are cast-it-or-lose-it.
- **[[kw:Channel (X)]]**: "When you cast X Focus, Keyword or Coin spells, do something." Coin Spells and keyword spells from other factions count too.
- **Spell-count payoffs** count casts "this turn" or "this game". [[unit:Harmonic Astrolabe]] counts **unique** Focus Spells, so a varied set of Focus units beats five copies of one.
- **Recasters** cast your spells again for free: Spires, Fizzlewick and [[unit:Invincible Cartomancer]].

**Win condition:** keep several Focus units on board, cast every spell each turn, and convert the cast count into permanent stats through Harmonic Astrolabe, Spellweaver or Captain Beatrix, Core-Crystal Astrolabe or Moonlit Strix.

**Meta status (community):**

- Take On The Moon said Season 8 Arcanists "turned the meta upside down".
- Vyper's first Arcanist build (2026-11-01) uses only Epic cards, so the faction is playable before you own Legendaries.
- The 2026-11-30 balance update changed Arcanists. The individual changes have not been published in a form we could collect, and the pages of Arcanist cards released before December 2026 still carry a "Check in game" note because of it, even though our card text was refreshed on 1 January 2027.
- **Season 10 (January 2027, my reading of the card text):** wide boards gained and single carries lost. [[unit:Captain Beatrix]] is a strong new team payoff. Starbound Zephyr pays less, Seeker Ambrose passes on only half its DMG, and Lightweaver Ambrose lost Piercing. The four relics also changed. Our text for Harmonic Astrolabe, Cosmic Astrolabe and Astral Zephyr changed too, but their card art did not, so those are corrections, not January changes.

## Core keywords

| Keyword | Official text | Elyra use |
|---|---|---|
| [[kw:Focus]] | Get my Focus Spell with Fading when you play me and at the start of each turn. | The engine. Seven slots carry Focus in most versions: Scribe, Herbalist, Magister, Spellwhip, Conjurer, Talos and Zephyr. Captain and Winger Beatrix and Goal-Horn and Arena Spire add it to two more. |
| [[kw:Channel (X)]] | When you cast X Focus, Keyword or Coin spells, do something. | Used by the Potioneers, Ramping Auraweaver, three Spires (Warded, Hovering and the basic Spire), the Strixes, [[unit:Midnight-Spark Astrolabe]], [[unit:Jingle-Globe Astrolabe]], the Beatrix cards except Spellweaver and Radiant, [[unit:Dangler Fizzlewick]], Zephyr, Zephyr Handler and Feather-Storm Zephyr. |
| [[kw:Fading]] | This unit is automatically discarded if it is in your hand at the end of your turn. | Applies to Focus Spells. Unused spells are lost at End Turn. |
| [[kw:Piercing]] | When attacking, this unit deals its damage to enemies in its target's column. | One attack hits the front unit and the one behind it. On [[unit:Moonlit Strix]] and [[unit:Titanic Talos]]. Titanic Talos's and [[unit:Goal-Horn Spire]]'s spells give it to any unit. |
| [[kw:Mend]] | If this unit's HP is below half, remove its negative status effects, then restore its HP to full and remove Mend. | One full heal. From [[unit:Monolithic Talos]] and [[unit:Tempestuous Strix]] (the [[relic:Rune Pouch]] relic also gives it, but is out of rotation in January). |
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
| [[unit:Warm-Up Auraweaver]] | 4/3 | B | Taunt. Death: an ally gets a random keyword until next turn and +3/+1 per Focus Spell you cast last turn. New in Season 10. It is the only Arcanist below Tier 5 with printed Taunt, so it buys time early. Steadfast Auraweaver scales far better. |
| [[unit:Top-Line Trio]] | 4/2 | C | When an Arcanist with Focus attacks, its targetable Focus Spell is cast on a random Arcanist ally, once per different spell each combat, and repeated for each different keyword it has (up to 4). New in Season 10. The start of a combat-cast board, see engine 5. [[unit:Line-Change Trio]] is the Epic version: one repeat if it has any keyword. |
| [[unit:Starlight-Hour Timebender]] | 5/4 | C | Hurt: get a Focus Spell you don't already hold, with no use limit. It has to take damage and shares Warped Timebender's slot, so Warped stays the pick. |

### Tier 4 (4 slots)

| Unit | Stats | Comm. | Why it matters |
|---|---|---|---|
| [[unit:Harmonic Astrolabe]] | 7/7 | S | End Turn: your units get +12/+12, repeated for each **unique** Focus Spell cast this turn. The faction's best Tier 4. |
| [[unit:Core-Crystal Astrolabe]] | 7/7 | A | Each Focus Spell you cast on a unit also gives it +10/+10 permanently. |
| [[unit:Cosmic Astrolabe]] | 7/7 | A | Start Turn: it and the ally to its left get +8/+16 per Focus Spell you cast last turn. |
| [[unit:Midnight-Spark Astrolabe]] | 7/7 | B | End Turn: for each unique Focus Spell cast this turn, an ally gets +2/+2 and a random keyword (up to 5) until next turn. Channel(2) improves the stats by +2/+2 everywhere. It buffs one ally per spell, while Harmonic buffs the whole board, so Harmonic stays the default. [[unit:Jingle-Globe Astrolabe]] is the Epic version without keywords. |
| [[unit:Transcendent Spire]] | 3/7 | A | Focus Spells you get at Start Turn are cast immediately on Arcanist allies **in its row**. Free casts that don't need your attention. |
| [[unit:Moonlit Strix]] | 6/9 | A | Piercing. Channel(1): +12/+6 permanently. |
| [[unit:Tempestuous Strix]] | 6/9 | A | Has +8/+16 per Focus Spell cast this game. Channel(1) gives it Revive, Mend or Taunt until next turn. |
| [[unit:Warded Spire]] | 3/7 | B | Channel(1): recast the spell onto a random Arcanist ally (3 uses). |
| [[unit:Surging Spire]] | 3/7 | B | Hurt: cast Arcane Surge on 2 allies (4 uses). |
| [[unit:Goal-Horn Spire]] | 3/7 | C | Focus: give a unit Piercing until next turn. Avenge(2): casts every unique targetable Focus Spell that other sources cast this combat on itself, 2 times. New in Season 10. The Avenge needs combat casts from another card, such as [[unit:Top-Line Trio]] or Warped Timebender, but the spell alone is one more unique cast for Harmonic Astrolabe from a slot that had none. [[unit:Arena Spire]] (Epic) gives the same spell, with Avenge(3) and one cast. |
| [[unit:Illuminated Conjurer]] | 5/3 | B | Focus: get a different Arcanist. Card advantage every turn. |

### Tier 5 (5 slots)

| Unit | Stats | Comm. | Why it matters |
|---|---|---|---|
| [[unit:Spellweaver Beatrix]] | 4/4 | S | Kickstart **and** Attack: your units get +6/+6 permanently per Focus Spell cast this turn. Golden doubles it to +12/+12. Check its (Cast: N) counter before you end the turn. |
| [[unit:Captain Beatrix]] | 4/4 | B | Focus: give an Arcanist Revive until next turn. Channel(1): your units get +6/+5 permanently. New in Season 10. It pays at once in the shop and also counts Coin and Keyword spells. I rate it above the planner's B. [[unit:Winger Beatrix]] (Epic) gives +3/+2 and a Flying spell. |
| [[unit:Astral Zephyr]] | 8/8 | S | Focus: an Arcanist gets +10/+10 and "Kickstart: summon a plain copy of me, then give it my DMG and keywords" until next turn. The copy hits as hard as your carry but does not get its built-up HP. |
| [[unit:Radiant Beatrix]] | 4/4 | A | End Turn: units in its row get +10/+10, repeated per Focus Spell cast this turn. |
| [[unit:Supreme Beatrix]] | 4/4 | A | Whenever you add a card, allies get +1/+2. Channel(3) improves this. |
| [[unit:Starbound Zephyr]] | 8/8 | A | Focus: a unit gets +9/+9, repeated for each Focus Spell cast this turn. Cast it last. |
| [[unit:Feather-Storm Zephyr]] | 8/8 | A | Focus gives your units "Kickstart: gain +2/+2". Channel(3) improves this by +2/+2 everywhere. The Epic [[unit:Zephyr Handler]] gains +1/+1 on every single cast, so it grows faster. |
| [[unit:Archmagus Fizzlewick]] | 6/9 | A | Taunt. End Turn: recast each unique Focus Spell cast this turn on your strongest Arcanist. |
| [[unit:Recursive Fizzlewick]] | 6/9 | A | End Turn: recast the last Focus Spell you cast this turn onto itself 3 times. |
| [[unit:Surging Fizzlewick]] | 6/9 | A | Kickstart: cast Arcane Surge on your units (Golden Arcane Surge when golden). |
| [[unit:Dangler Fizzlewick]] | 6/9 | B | Flying. Channel(2): in combat, 2 random allies get one of its keywords. Death: every unique Focus Spell it received this combat is cast on a random Arcanist ally twice. New in Season 10. It only works with combat casts, so Recursive and Archmagus stay ahead. |
| [[unit:Seeker Ambrose]] | 10/10 | A | Kickstart: double its stats, then give half its DMG to your weakest unit. |
| [[unit:Lightweaver Ambrose]] | 10/10 | A | Multistrike. Attack: double its DMG (golden: triple). It has no Piercing of its own, so give it Titanic Talos's spell. |
| [[unit:Ice-Doc Ambrose]] | 10/10 | B | After you cast 40 Spells in one combat, it summons the strongest ally that died. New in Season 10. 40 combat casts is very hard to reach, so I would not equip it over Lightweaver, Seeker or Binder. |
| [[unit:Titanic Talos]] | 5/5 | A | Piercing. Focus: give a unit Piercing and "Kickstart: double my DMG" until next turn. |
| [[unit:Attack-Mode Talos]] | 5/5 | A | Focus: give a unit Multistrike until next turn. Attack: it gains your strongest unit's DMG. |
| [[unit:Hype-Man Talos]] | 5/5 | B | Focus: 2 Arcanist allies get a random keyword until next turn. New in Season 10. Fine as a unique spell, but Titanic and Attack-Mode give the keyword you want every time. |

## Engines & build lines

arcanerushed.app describes one Focus engine with sub-themes (spell payoffs, Piercing lane, row buffs, front-line control). The five lines below are my own split, based on which slots each one needs. ⚠ marks slot clashes.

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
  - [[unit:Goal-Horn Spire]], for a unique spell from the Spire slot
- **Why it works:** with four Focus units you start each turn with four spells, and Harmonic Astrolabe pays +12/+12 to every unit per unique spell, plus one more +12/+12. Spellweaver Beatrix turns the same cast count into permanent stats in combat.
- **Spellweaver or Captain?** With 5 casts, Spellweaver gives +30/+30 at Kickstart and again on each attack, if she lives. [[unit:Captain Beatrix]] gives +30/+25 in the shop, no matter what happens in the fight, and brings a spell of her own. Spellweaver has the higher ceiling; Captain is safer.
- ⚠ Harmonic Astrolabe excludes Core-Crystal Astrolabe and Cosmic Astrolabe. Spellweaver Beatrix excludes Captain, Radiant and Supreme Beatrix.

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
  - [[unit:Titanic Talos]], whose spell gives Lightweaver the Piercing it lacks
  - [[unit:Captain Beatrix]], who pays on the same Channel casts
  - [[unit:Experimental Potioneer]] or [[unit:Elixir-Master Potioneer]] (same Potioneer slot, so pick one)
  - Hero [[hero:Dean Crystallos]], if your front units lack Piercing
- **Why it works:** Piercing hits the target and the enemy behind it in the same column. Channel stats on Moonlit Strix are permanent, so a Piercing Strix that has been fed a dozen casts kills two units per swing.
- ⚠ Lightweaver Ambrose shares a slot with Seeker Ambrose.

### 4. Astral Zephyr carry

- **Core cards:**
  - [[unit:Astral Zephyr]]
  - [[unit:Core-Crystal Astrolabe]]
  - [[unit:Seeker Ambrose]]
  - [[unit:Archmagus Fizzlewick]]
  - [[unit:Transcendent Spire]]
- **Why it works:** build one Arcanist carry with Core-Crystal's +10/+10 per cast and Fizzlewick's End Turn recasts. Astral Zephyr's spell then makes that carry summon a plain copy at Kickstart with the carry's DMG and keywords. Seeker Ambrose doubles its own stats and passes half its DMG to your weakest unit.
- **The copy's limit:** it does not have the carry's built-up HP, so it is a second attacker, not a second wall. [[unit:Tempestuous Strix]] is the best target, because its bonus is a printed Ongoing that a plain copy should have too (my reading; check it in game). If you want one big unit, [[unit:Recursive Fizzlewick]] with [[unit:Starbound Zephyr]] is the sturdier version of this line.
- ⚠ Core-Crystal Astrolabe takes Harmonic Astrolabe's slot.

### 5. Combat casts (Season 10, experimental)

- **Core cards:**
  - [[unit:Top-Line Trio]]
  - Focus units with single-target spells: [[unit:Synchronized Magister]], [[unit:Draconic Scribe]], [[unit:Goal-Horn Spire]]
  - [[unit:Core-Crystal Astrolabe]]
  - [[unit:Captain Beatrix]]
  - The [[relic:Number-One Hand]] relic
- **Why it works:** each Focus unit that attacks casts its spell once, plus once per keyword it has. Number-One Hand gives every ally a keyword each turn. If those casts count as yours, Core-Crystal Astrolabe and Captain Beatrix turn them into permanent stats.
- **My analysis:** the text does not confirm that these casts count for "you cast" effects. Most Focus units are also small and must live long enough to attack. Treat this as a side plan until you have checked the numbers after a fight.
- ⚠ Uses the Trio slot, so it gives up Concentric Trio.

## Best heroes

Exactly 5 heroes must be equipped per dealer, and only heroes of the run's 3 active faction dealers are offered (official Overhaul FAQ). Community tiers come from arcanerushed.app (opinion, not official) and were voted before Season 10.

| Rank | Hero | Rarity / type | Community tier | Why |
|---|---|---|---|---|
| 1 | [[hero:Sir Hoots]] | Legendary, Passive | A | Whenever you cast a spell or add a card, your units get +1/+1. Every Focus Spell becomes a team buff. |
| 2 | [[hero:Mentor Hans]] | Epic, Passive | A | End Turn: cast a random Focus Spell. A free cast for Channel and the counters. |
| 3 | [[hero:Astrid#Commander_SK_17_28]] | Legendary, Passive | A | Start Turn: get a random Focus Spell. This is Elyra's Legendary Astrid. A different Common hero with the same name belongs to Gorm. |
| 4 | [[hero:Professor Cogglethorp]] | Legendary, Passive | B | After you add 3 cards, gain 2 Coins (3 uses). If Focus Spells count as added cards, as the wording suggests, it triggers quickly (my reading; not confirmed). |
| 5 | [[hero:Dean Crystallos]] | Legendary, Passive | B | Kickstart: your 2 front-left units get Piercing. Turns any two front units into lane-clearers. |
| 6 | [[hero:Lily]] | Rare, Active (1 Coin) | B | Get a random Focus Spell. One more unique spell for Harmonic Astrolabe. |
| 7 | [[hero:Owlbert]] | Epic, Passive | B | End Turn: front row +3 DMG, back row +3 HP. Fits boards that already sort units by row (my analysis). |
| 8 | [[hero:Bench Boss V]] | Legendary, Passive | none yet | New in Season 10. End Turn: an ally gets Barrier until next turn. The first time a Barrier breaks in combat, half the DMG that broke it hits a random enemy. Solid protection, but it adds no casts or stats, so I rank it below the spell heroes. |
| 9 | [[hero:Beakachu]] | Rare, Passive | B | Start Turn: get a Coin. Plain economy. |

**Fallback picks:** if you lack Legendaries, [[hero:Reina]] (Common: +1 DMG to a random ally per spell cast) and [[hero:Britta Brighteyes]] (Rare: Channel(1) buffs units in the Shop) still fit the plan.

## Relics worth taking

Elyra has eight relics, all dealer-exclusive and at EPIC level. The January 2027 rotation (1 January to 1 February) offers four new ones. The ratings are my own.

| Shop tier | Relic | Official text | Take it when |
|---|---|---|---|
| 2 | [[relic:Iridescent Skates]] | Get a Spell: Give an ally a random keyword. | A single cast, so it is the weakest of the four. No duration is printed, so put it on a unit you will keep. |
| 3 | [[relic:Lucky Helmet]] | The first Spell you cast each turn triggers twice (3 uses). | Open those three turns with a big spell, such as [[unit:Ascending Spellwhip]]'s or [[unit:Illuminated Conjurer]]'s. Not Starbound Zephyr's, which wants to be last. |
| 4 | [[relic:Number-One Hand]] | End Turn: give your allies a random keyword until next turn. | Almost always: it has no use limit and helps the whole board. Best with [[unit:Top-Line Trio]]. |
| 5 | [[relic:Owl-Crest Jersey]] | When you sell a unit for the first time each turn, replace a unit in the Shop with a plain copy of it. | With Play and Sell units. Sell [[unit:Wall-Breaking Cartomancer]], buy it back and play it: 2 Focus Spells for 2 Coins net. |

**Out of rotation in January:** [[relic:Beatrix's Decree]] (Tier 2, a random Focus Spell on your first buy each turn), [[relic:Phantom Quill]] (Tier 3, +1/+2 to a random ally per spell), [[relic:Tome of Wisdom]] (Tier 4, a Focus Arcanist at Start Turn, 4 uses) and [[relic:Rune Pouch]] (Tier 5, Kickstart: Mend for 3 allies). They were offered in November and December 2026. Without Decree and Tome you get fewer free spells, so your Focus units and heroes have to supply the casts.

When an Arcanist run also has another dealer active, compare these against that dealer's relic at the same tier.

## Spells

- **Focus Spells (40):** one per Focus card, named "<card>'s Focus Spell", except [[spell:Arcane Surge]] from Surging Magister. Their effect is the "Focus:" text on the parent unit. The official wiki shows spell text only inside card images; our data has all 40 transcribed from that art. They have Fading.
- **Coin and keyword spells also count for Channel:**
  - Elyra's own [[unit:Nocturnal Bubo]] and [[unit:Slumbering Bubo]]
  - Other dealers: [[unit:Inebriated Minstrel]] (Barmund), [[unit:Doubletime Battle Caster]] (Jingle Jack), [[unit:Hatchling Doubler]] (Gulfang), [[unit:Menacing Carp Diem]] (Tuck), [[unit:Zombie Taxman]] (Mortimer)
- **Dealer spells** are a different thing from Focus, Coin and keyword spells. The official Spells entry: "Spells are used in both Clan War and Gauntlet. All players share a pool of 18 spells, which changes each season." The official Clan War guide: "You can use Dealer Spells during Prep Runs; 1 Spell draw every other turn for up to 6 Spells total." So dealer spells are **not part of standard ranked runs**; they only appear in Clan War Prep Runs and Gauntlet. Focus, Coin and keyword spells come from your cards, so they appear in every run. The official rotation data shows the dealer-spell pool has changed weekly since June 2026. All 173 dealer spells have effect text on our [Spells](/spells) page, transcribed from the official card art (card-art transcription).

**Hand management:** the hand holds 6 cards, including spells, and a card that arrives when it is full is destroyed. With 3–4 Focus units plus Astrid, you can fill your hand at Start Turn. Cast spells before you buy units, or the units you buy have nowhere to go.

## Positioning

The board has two rows: slots 1–3 in front, 4–6 behind. Columns pair slots 1/4, 2/5 and 3/6. Units act in slot order 1→6.

- **Piercing units (Moonlit Strix, Titanic Talos, or anyone with Titanic Talos's spell) hit a whole column.** Against a full enemy board, every front-row target has a unit behind it, so Piercing almost always hits two.
- **Dean Crystallos gives Piercing to your front-left two units.** Put your highest-DMG front units in slots 1 and 2.
- **Row buffs:**
  - Radiant Beatrix buffs its own row.
  - Transcendent Spire casts only on Arcanist allies in its row.
  - Owlbert gives DMG to the front row and HP to the back.
  - Stack each payoff and its targets in the same row.
- **Directional buffs:**
  - Steadfast Auraweaver buffs "the ally in front of me": put it in slots 4–6 behind your carry.
  - Cosmic Astrolabe buffs "the ally to my left".
- **Front line:** [[unit:Archmagus Fizzlewick]], [[unit:Monolithic Talos]], [[unit:Binder Ambrose]] and the Tier 3 [[unit:Warm-Up Auraweaver]] have Taunt. Many cheap Arcanists have 1–2 HP (Spellwhips 4/1, Magisters 2/1), so keep them shielded in the back once they have done their job in the shop.
- **Seeker and August Ambrose** pass DMG to your **weakest** unit (Seeker half of it, August all of it). Make sure that unit can use it, for example a Multistrike or Piercing unit, not a 1-HP token that dies first.

## Game plan

### Early (Tier 1–2)

- Get two Focus units with different spells: Draconic Scribe plus Lotus-Cutting Herbalist or Surging Magister.
- Add Bubo for economy.
- Cast every spell every turn. Spells you don't cast fade, and casts "this game" are what scale Auraweaver and Tempestuous Strix later.

### Mid (Tier 3–4)

- Relentless Spellwhip and Steadfast Auraweaver hold the board.
- Harmonic Astrolabe is the priority Tier 4 pick.
- A Spire turns Start Turn spells into free casts.
- Take Lucky Helmet at Tier 3 and Number-One Hand at Tier 4.

### Late (Tier 5)

- Spellweaver or Captain Beatrix, with the Zephyr your loadout is built for.
- Play the Zephyr or Starbound spell **last** in the turn so it counts every earlier cast.

### Group Stage vs Final Stage

- **Group Stage (points):** Arcanist boards are fragile until about Tier 3, then scale every turn. Spend early turns on economy (Sage Bubo, Cogglethorp) and Focus units rather than tempo.
- **Final Stage (Hearts; draws are safe):** at this point you have the most casts "this game". Tempestuous Strix and the Auraweavers peak here. Captain Beatrix's Revive spell or Monolithic Talos's Mend helps against opponents built to burst.

## Pairing & Jingle Jack runs

- **Many Elyra payoffs hit any faction:**
  - Lotus-Cutting Herbalist and Relentless Spellwhip ("your units")
  - Harmonic Astrolabe ("your units")
  - Spellweaver and Captain Beatrix ("your units")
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
- **"Until next turn" buffs.** Herbalist variants, Spellwhip Charmer and Arcane Surge reset. Lean on permanent sources (Lotus-Cutting Herbalist, Core-Crystal Astrolabe, Moonlit Strix, Spellweaver or Captain Beatrix).
- **Single-carry lines** (Astral Zephyr, Seeker Ambrose) lose to "destroy" and copy effects such as [[unit:Deadly Joke]], or to giving the carry Cursed ([[unit:Bloodiest Mary]]).
- **Action-heavy turns.** The plan needs many shop actions and a free hand slot. A full hand of Fading spells and no Coins is a wasted turn.

## Common mistakes

- **Equipping by rarity alone.** Elyra's slots have several Legendaries each with different roles. Card Quick Equip picks the rarest card and, among equals, keeps whatever is already equipped. Choose Harmonic, Core-Crystal or Cosmic Astrolabe, and Spellweaver, Captain, Radiant or Supreme Beatrix, by line.
- **Casting the scaler first.** Starbound Zephyr's spell counts casts this turn, so cast the small spells first. Captain Beatrix is the opposite: play her before you cast anything.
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
