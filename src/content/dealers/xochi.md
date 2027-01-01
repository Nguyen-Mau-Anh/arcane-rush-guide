---
title: Xochi — Aztec guide
summary: How Xochi's Aztecs speed up Ritual countdowns, feed Sacrifice counters and cash out into 25/25 Guardians and Paragons, with the units, heroes and relics that make each line work.
order: 10
---

[[dealer:xochi]] is the Aztec dealer (official id `SK_14`). He has the second-largest pool of the 14 dealers (after Gulfang's 134): 123 cards over 20 unit slots (3 / 4 / 4 / 4 / 5 by tier) and 39 heroes. His attachments are big units that his cards fetch for you:

- **4 Guardians**, all Tier 5 Legendary 25/25: [[unit:Kukulkan Guardian]], [[unit:Ocelotl Guardian]], [[unit:Xolotl Guardian]], [[unit:Tezcatlipoca Guardian]].
- **7 Paragons**, all Legendary: three 15/15s at Tiers 2–4 (for example [[unit:Ehecatl Paragon]] at Tier 3) and four 25/25s at Tier 5. They were released on 2026-12-01 (the start of Season 9) together with the "Jingle Bell Brawl" pack, whose Xochi cards create them.

Card stats are official (wiki). Effect text and "CT" (community tier) come from arcanerushed.app and are community data.

**Balance note:** the official 30 Nov 2026 balance update changed Aztec cards. Our effect text comes from community data labelled 1 Oct 2026 (app 2.11.10) and our stats from the official wiki (patch 2.8.2), so much of it may predate the update, and every Aztec card page on this site carries a "Check in game" note. The individual changes have not been collected yet ([Unknowns](/guides/unknowns)). The text was pulled again on 1 January 2027, which corrected six golden cards and [[unit:Xolotl Guardian]].

## Identity & how this faction wins

Xochi runs on **countdowns**:

- **[[kw:Ritual]]** (official): reduce X by 1 at the start of each turn; at 0, do something and reset.
- **[[kw:Sacrifice]]** (official): remove a unit and reduce your units' Rituals by 1.

Every Sacrifice therefore does two jobs. It feeds "when a unit is sacrificed" payoffs, and it pushes every Ritual on your board one step closer to firing.

There are two ways to win:

1. **Ritual engine.** Speed up Rituals so they fire repeatedly. Fill the board with units that buff whenever a Ritual is reduced or triggered, and pull Guardians from [[unit:Altar of Quetzal]].
2. **Sacrifice engine.** Throw away cheap units, including units still in the **Shop**, to stack counters on [[unit:Crimson Tonalli]] (Kickstart: your units +10/+10 per unit sacrificed this game) and [[unit:Sacrificial Chalchi]] (+6/+6 to your units per sacrifice).

Community view (arcanerushed, summarised in our words): the core loop pumps the units sitting in the Shop and then cashes those pumped units in. It names [[unit:Primordial Exorcist]] and [[unit:Flexing Cuicapicqui]] as the Shop pumpers and Xolotl Guardian's Ritual as the cash-in, and treats an Aztec board missing either half as weak. Xolotl Guardian's card-art text backs the cash-in half: "Ritual(2): Absorb the units in the Shop, keep half of their stats and Refresh it." (card-art transcription).

## Core keywords

| Keyword | Official meaning | Xochi use |
|---|---|---|
| [[kw:Ritual]] | X drops by 1 each Start Turn; at 0 the effect fires and X resets | 49 Xochi cards carry it. Small X (1–2) fires almost every turn |
| [[kw:Sacrifice]] | Remove a unit; your units' Rituals −1 | Fodder and Ritual acceleration in one |
| [[kw:Ongoing]] | Active while on board | The "when a Ritual is reduced / unit is sacrificed" payoffs |
| [[kw:Play]] | On play from hand | Most Sacrifice enablers (Mazatl, Wind Splitter) |
| [[kw:Blood Bond]] | Damage I take is also dealt to another ally with Blood Bond | Xochi puts it on **enemies** (Acolmiztli, Tonalli), so your hits spread across their board |
| [[kw:Kickstart]] | Start of combat | Cashes in sacrifice counters (Crimson Tonalli, [[unit:Cosmic Ruler]]) |

**Spells he generates:**

- [[spell:Offering Spell]]: the official data links it to Sacrifice.
- [[spell:Blessing Spell]]: an Aztec spell from [[unit:Lurking Wind Splitter]], [[relic:Ritual Mask]] and [[relic:Destroyer's Mace]].

Neither spell has verified effect text in our data.

## Key units by tier

Each table picks out the standout versions, so one slot can appear more than once. Stats are the official base stats of that exact version; golden doubles them.

### Tier 1

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Coyotl Fetcher]] | 3/3 | C | Play and Death: an Offering Spell each. Early Sacrifice fuel |
| [[unit:Papalotl Coinbearer]] | 3/2 | C | Play, Ritual(2) and Sell all give a Coin next turn (golden: 2 Coins each time, 3 uses in total). Economy |
| [[unit:Flowing Ameyalli]] | 2/4 | C | Ritual(1): +3/+3 to itself every turn (golden +6/+6, still Ritual(1)). arcanerushed lists it in the Ritual line |

### Tier 2

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Mazatl Sprite]] | 3/3 | B | Play: Sacrifice a unit to get an Aztec of its Tier. Card-neutral sacrifice |
| [[unit:Floating Ghost Stepper]] | 2/3 | B | Each time an ally's Ritual triggers, your units get +2/+2 |
| [[unit:Zealous Spear Thrower]] | 4/3 | C | Start Turn: reduce 2 allies' Rituals by 1 |
| [[unit:Blood-Pledge Spear Thrower]] | 4/3 | B | Play: an ally gets +2/+2 per Aztec on board, then it Sacrifices itself and gains 1 Coin |
| [[unit:Gift-Knitting Bloodblade]] | 2/4 | C | Ritual(1): gains +3/+3 everywhere. When sacrificed, passes half its stats to your strongest ally |

### Tier 3

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Swung Drummer]] | 3/5 | A | Sell: your units +4/+4 and **all** Rituals −1. In our view the best sell-for-value card in the pool |
| [[unit:Eclipse Manifest]] | 4/3 | C | Ritual(2): allies +5/+5 |
| [[unit:Lurking Wind Splitter]] | 5/2 | B | Play: Sacrifice a unit for +3/+3 to your units, plus a Blessing Spell if it was an ally |
| [[unit:Duping Wind Splitter]] | 5/2 | D | Play: Sacrifice a random **Shop** unit and give its stats to an ally. Low community grade, but it converts Shop buffs (see Shop engine) |
| [[unit:Swinging Soldier]] | 4/4 | C | Ritual(2): get an Aztec (2 uses). Card flow |
| [[unit:Pa-Rum-Pum Drummer]] | 3/5 | C | Ritual(1): +4/+4. When sacrificed, Discover a Paragon |

### Tier 4

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Crimson Tonalli]] | 6/5 | **S** | Taunt. Kickstart: your units +10/+10 per unit sacrificed this game. The Sacrifice finisher (Fire & Blood pack) |
| [[unit:Lady Tonalli's Bond]] | 6/5 | B | End Turn: +3/+3 for each time an ally's Ritual was reduced this turn |
| [[unit:Flexing Cuicapicqui]] | 7/3 | B | When an ally is sacrificed, Shop units get +4/+4 this game and the whole current Shop is sacrificed |
| [[unit:Momentous Weaver]] / [[unit:Celestial Weaver]] | 5/7 | B | Each Aztec you play gives your units +4/+4 (golden +8/+8). Celestial also has Ritual(2): an ally gets a random keyword (golden: 2 keywords) |
| [[unit:Sunspear Warden]] | 4/6 | C | Get a Guardian when an ally is sacrificed (1 use; 2 golden) |
| [[unit:Gold-Sleigh Sunspear]] | 4/6 | C | Play: Sacrifice itself to Discover a Paragon carrying half its stats |

### Tier 5

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Altar of Quetzal]] | 4/9 | **S** | Ritual(7): Discover a Guardian (2 uses). Accelerators make it fire much sooner |
| [[unit:Sacrificial Chalchi]] | 6/10 | A | Each time a unit is sacrificed, your units +6/+6 |
| [[unit:Beach Bod Chalchi]] | 6/10 | A | Start Turn: allies +3/+3 per unit sacrificed this game |
| [[unit:Slammin' Chalchi]] | 6/10 | B | When a Ritual triggers, trigger it again (3 uses) |
| [[unit:Primordial Vengeance]] | 7/6 | A | Start Turn: your units' Rituals −2. The strongest accelerator |
| [[unit:Primordial Exorcist]] | 7/6 | A | Ritual(1): Shop units +2/+2 this game and your front row +5/+5 |
| [[unit:Cosmic Ruler]] / [[unit:Supreme Ruler]] | 11/7 | B | Kickstart scalers off your sacrifices |
| [[unit:Spirit of the Season Oracle]] | 8/8 | C | Ritual(3): Paragons and Guardians everywhere +4/+4, and it grows with each sacrifice |

## Engines & build lines

arcanerushed lists two play styles, Rituals and Sacrifice. Their card lists overlap a lot. We split out the Shop engine and Paragons as separate plans.

### 1. Rituals

- **Accelerators:**
  - [[unit:Primordial Vengeance]]
  - [[unit:Zealous Spear Thrower]]
  - [[unit:Swung Drummer]]
  - [[relic:Marching Beat]]
  - Every Sacrifice, which drops all your Rituals by 1
- **Payoffs on reduce or trigger:**
  - [[unit:Floating Ghost Stepper]]
  - [[unit:Channeling Ghost Stepper]]
  - [[unit:Ceremonial Chalchi]]
  - [[unit:Lady Tonalli's Bond]]
  - [[unit:Astral Ghost Stepper]]
  - [[unit:Primordial Shifter]] (+5/+5 every time any ally's Ritual is reduced)
- **Multipliers:** [[unit:Slammin' Chalchi]] repeats Ritual triggers. [[unit:Gloating Weaver]] fires an ally's Ritual twice on Play, then Sacrifices it.
- **Finishers:** [[unit:Altar of Quetzal]] for Guardians, and [[unit:Eclipse Manifest]] for team stats.

### 2. Sacrifice

- **Enablers:**
  - The Mazatl family
  - [[unit:Lurking Wind Splitter]]
  - Self-sacrificing cards: [[unit:Blood-Pledge Spear Thrower]], [[unit:Devoted Spear Thrower]], [[unit:Thumping Drummer]], [[unit:Drummer Offering]]
  - [[unit:Primordial Unity]], which sacrifices the first unit you play each turn and absorbs it
- **Payoffs:** [[unit:Crimson Tonalli]], [[unit:Sacrificial Chalchi]], [[unit:Beach Bod Chalchi]], [[unit:Supreme Ruler]], [[unit:Starbound Ruler]].
- **Relic:** [[relic:Imperial Urn]] (January) gives your other units +2/+2 for every sacrifice or sell. [[relic:Ancient Crest]], which hands back a plain copy of a sacrificed unit, is out of rotation in January.

### 3. Shop engine (buff the Shop, then take it)

Several Aztec cards act on units **in the Shop**:

- **Buff the Shop:**
  - [[unit:Primordial Exorcist]] and [[unit:Primordial Host]]
  - [[unit:Flexing Cuicapicqui]] and [[unit:Festive Cuicapicqui]]
  - The signature relic `Relic_SK_14_1`, also named [[relic:Ritual Dagger#Relic_SK_14_1]]: Shop units +3/+3 this game (in the January rotation, Tier 2)
- **Sacrifice Shop units:** the Sunspear family, [[unit:Tide Bender]], and [[unit:Candy-Cane Soldier]] / [[unit:Sled-Ride Soldier]] (these replace non-Aztec Shop units with Aztecs).
- **Convert Shop stats:**
  - [[unit:Duping Wind Splitter]]: Shop unit's stats go to an ally.
  - [[unit:Mazatl Seeker]]: steals a Shop unit with +3/+3.
  - Xolotl Guardian, according to arcanerushed.

Shop units buffed "this game" keep the buff, so every unit you then buy arrives pre-pumped.

**Open question:** we have no official confirmation whether sacrificing a Shop unit counts toward "units you sacrificed this game" counters. Crimson Tonalli and Sacrificial Chalchi say "unit", not "ally", which suggests it might. Test it in game before relying on it.

### 4. Paragons (added in Season 9)

The December 2026 pack added Paragon generators:

- [[unit:Pa-Rum-Pum Drummer]] and [[unit:Jolly Drummer]]
- [[unit:Gold-Sleigh Sunspear]] and [[unit:Gift-Bearing Sunspear]]
- [[unit:Snowball-Fight Ruler]] and [[unit:Snow-Shield Ruler]]

Most of them create the Paragon when sacrificed. [[unit:Spirit of the Season Oracle]] buffs Paragons and Guardians everywhere.

Paragon and Guardian text below is a card-art transcription (the official wiki prints it only on the card images). Golden versions double the numbers or targets.

| Paragon | Tier | Stats | Effect |
|---|---|---|---|
| [[unit:Yacatecuhtli Paragon]] | 2 | 15/15 | Ritual(6): Sacrifice me. Ongoing: When you sacrifice me, gain 1 Coin for each unit sacrificed this turn, up to 7. (Sacrificed: 0) |
| [[unit:Ehecatl Paragon]] | 3 | 15/15 | Ritual(2): Reduce the ally to my left's Rituals by 1. Has +4/+4 for each time a unit's Ritual has been reduced this game. (Rituals: 0) |
| [[unit:Xipe Totec Paragon]] | 4 | 15/15 | Ongoing: When you play a non-Aztec unit, sacrifice it and get an Aztec of the same tier. (2 left!) |
| [[unit:Matlalcueitl Paragon]] | 5 | 25/25 | Ritual(12): Sacrifice the unit to my left to gain 1 Coin and split half its stats evenly among your units. (3 left!) |
| [[unit:Huitzilopochtli Paragon]] | 5 | 25/25 | Kickstart and Attack: Give an enemy Blood Bond. Death: Deal my DMG to enemies with Blood Bond. |
| [[unit:Metztli Paragon]] | 5 | 25/25 | Taunt. Mend. Hurt: Give an enemy Blood Bond. Death: Give allies in my row Barrier and Mend. |
| [[unit:Tonatiuh Paragon]] | 5 | 25/25 | Ongoing: When you sacrifice an ally, give Aztecs everywhere +3/+3 and improve this by +3/+3. |

| Guardian | Tier | Stats | Effect |
|---|---|---|---|
| [[unit:Kukulkan Guardian]] | 5 | 25/25 | Play: Sacrifice a unit. Death: Summon an exact copy of different strongest Aztec you sacrificed this game and give it Cursed. |
| [[unit:Ocelotl Guardian]] | 5 | 25/25 | Kickstart: Equalize my DMG to the different strongest ally. Death: Split half of my DMG between your different Aztecs. |
| [[unit:Xolotl Guardian]] | 5 | 25/25 | Ritual(2): Absorb the units in the Shop, keep half of their stats and Refresh it. Attack: Give an enemy Blood Bond, then deal quarter my DMG to it. (Golden: two enemies, still a quarter each) |
| [[unit:Tezcatlipoca Guardian]] | 5 | 25/25 | Kickstart: Gain half the stats of all units you sacrificed this game. |

What stands out (our analysis): [[unit:Tonatiuh Paragon]] grows with every sacrifice and buffs Aztecs everywhere, so it rewards the Sacrifice plan most. [[unit:Yacatecuhtli Paragon]] is an economy piece that pays Coins for a big sacrifice turn (the cap dropped from 10 to 7 Coins in December 2026). [[unit:Ehecatl Paragon]] now speeds up only the ally to its left, so put your best Ritual unit there. [[unit:Matlalcueitl Paragon]] now passes on only half of the sacrificed unit's stats, so don't feed it a carry. [[unit:Xipe Totec Paragon]] converts off-faction units you play into Aztecs, which helps when your shop shows other factions. [[unit:Xolotl Guardian]] is worth taking for its Shop absorb, not its attack: the Attack damage is now only a quarter of its DMG (it was half), so a 25-DMG body deals about 6 extra damage per swing.

## Best heroes

| # | Hero | Rarity | CT | Ability (official) | Why |
|---|---|---|---|---|---|
| 1 | [[hero:The Golden Sentinel]] | Epic | **S** | When you have 1 unit left, make it Golden and give it 3 random keywords (once) | Vyper reportedly rates it best or second-best overall, and best for tempo |
| 2 | [[hero:Elder Tezozomoc]] | Legendary | A | End Turn: get a Coin Spell. Kickstart: units gain stats equal to Shop Tier per card in hand | Reported as Vyper's "safest" pick: economy plus scaling |
| 3 | [[hero:Nara Heartwhisper]] | Rare | A | End Turn: units +1 HP until next turn; units that die next combat keep it permanently | Steady, fits a wide board |
| 4 | [[hero:Nahuani]] | Epic | B | Get a plain copy of a random board unit, with a delay that grows by 1 turn each time | Extra bodies, and Sacrifice fodder |
| 5 | [[hero:Paladin Galathil]] | Epic | B | Active (1 gold): a unit gets "Hurt: give your units a random keyword" until next turn | Keyword stacking on Guardians |
| — | [[hero:Auric Dancer]] | Epic | C | Every 2 turns, makes a random Shop unit Golden (4 uses) | Flagged "recommended" by the community despite a C grade |
| — | [[hero:Arrogant Itzpapa]] | Rare | C | Kickstart: back-right ally gets Barrier and Taunt | Protects a key back-row payoff |

The Golden Sentinel's numeric community score is low (3) even though its tier is S. The planner's pick note cites Vyper's rating, so treat the S as a creator recommendation.

## Relics worth taking

Relics rotate (official FAQ: on a seasonal basis, possibly with mid-season updates). In the official rotation data Xochi's set has changed every month so far, always one relic per shop tier.

**January 2027 (current rotation, 1 January to 1 February).** Three of the four are Xochi signature relics.

| Tier | Relic | Effect (Epic) | Verdict (our opinion) |
|---|---|---|---|
| 2 | [[relic:Ritual Dagger#Relic_SK_14_1]] | Shop units get +3/+3 this game | Every unit you buy or steal from then on is bigger. Best with the Shop engine, fine in any line |
| 3 | [[relic:Imperial Urn]] | When you sacrifice **or sell** a unit, give other units +2/+2 | The best of the month. Works with every Sacrifice and with Swung Drummer sells |
| 4 | [[relic:Skypiercer]] | Kickstart: 2 random enemies get Blood Bond | Combat help only. Good with [[unit:Huitzilopochtli Paragon]], weak for the sacrifice counters |
| 5 | [[relic:Radiant Idol#Relic_SK_14_2]] | Your first Refresh each turn gives the Shop's units a random keyword | Free keywords on everything you buy or steal late |

Compared with December, the Shop engine gains (Dagger, Idol) and the Ritual engine loses its Tier 2 accelerator, [[relic:Marching Beat]].

**From earlier rotations:**

- [[relic:Marching Beat]] (signature, T2; December): Start Turn: reduce a random ally's Ritual by 1.
- [[relic:Ancient Crest]] (T4; August, October, December): once per turn, sacrificing a unit returns a plain copy (2 uses).
- [[relic:Fortune Blade]] (signature, T5; December): the first 2 sacrifices or sells each turn give a Coin.
- [[relic:Sun Medallion]] (T3): the first Aztec each turn costs 1 less.

**Name twins:** January's Radiant Idol and Ritual Dagger are the signature versions (`Relic_SK_14_2` and `Relic_SK_14_1`). A different [[relic:Radiant Idol#Relic_S9_56]] pays Coins when you trigger a Play or Ritual ability, and a different [[relic:Ritual Dagger#Relic_S9_50]] gives the next 3 units you buy +2/+2.

## Spells

- **Generated:** [[spell:Offering Spell]] from the Coyotl and Spear Thrower families, and [[spell:Blessing Spell]] from Wind Splitter and relics. Both take a hand slot (6-card limit, overflow destroyed). Use Offerings promptly so they don't clog the hand.
- **Dealer Spells (Clan War and Gauntlet only):** an official shared pool of 18 (official Spells entry). The official Spells entry says the pool "changes each season"; the official rotation data shows it has changed weekly since June 2026. All four December 2026 pools included [[spell:Staff of Devotion]] ("Sacrifice a unit, then give its stats to a random ally.") and week 1 also had [[spell:Chieftain's Seat]] ("Give Rage to units in the current Shop."). That text is a card-art transcription; Staff of Devotion is a sacrifice, so it advances Xochi's Sacrifice counters. Neither is in the first January 2027 pool.

## Positioning

Official: slots 1→6 set the attack, Kickstart and End Turn order, and front units shield the unit behind them.

- **Guardians and Paragons in front.** Guardians are 25/25 and Paragons 15/15 or 25/25, and arcanerushed recommends using Guardians as front-row tanks and attackers. [[unit:Crimson Tonalli]] has Taunt, so it can sit anywhere and still draw attacks.
- **Front row gets Exorcist buffs.** [[unit:Primordial Exorcist]] and [[unit:Primordial Host]] buff *your front row* units. Put your keepers there.
- **Accelerators early in the order.** arcanerushed advises putting Ritual accelerators that fire on Kickstart or End Turn in earlier slots, so their ticks resolve before the payoffs check.
- **Row-based cards.** [[unit:Channeling Ghost Stepper]] buffs units in its row. [[unit:Weaver]] (Rare) buffs its row when you play an Aztec.
- **"In front of me" and "to my right".**
  - [[unit:Primordial Shifter]] and [[unit:Primordial Ritualist]] transfer stats to the unit in front of them, so put them in the back row behind your carry.
  - [[unit:Playday Oracle]] sacrifices the unit to its right each Start Turn and summons a plain copy.
- **Go wide.** arcanerushed: more units on board means more actions and Ritual progress. Officially, the side with more units attacks first.

## Game plan

**Early (Tiers 1–2).**

- Take economy ([[unit:Papalotl Coinbearer]]) and Offering sources.
- Add one cheap Ritual body that grows every turn, such as [[unit:Flowing Ameyalli]].
- If you see [[unit:Mazatl Sprite]], sacrifice your weakest Tier 1 for a fresh Aztec of the same tier. That is card-neutral and starts your sacrifice counter.

**Mid (Tiers 3–4).**

- [[unit:Swung Drummer]] is a premium pickup: buy it, sell it for +4/+4 to the team and −1 on all Rituals.
- Decide your direction:
  - Crimson Tonalli → Sacrifice.
  - Ghost Steppers plus accelerators → Rituals.
- Start Altar of Quetzal's 7-turn countdown as early as you can afford, because accelerators cut it down.

**Late (Tier 5).**

- Add [[unit:Sacrificial Chalchi]] or [[unit:Primordial Vengeance]] depending on the line.
- Guardians from Altar of Quetzal (2 Discovers) or [[unit:Sunspear Warden]] are your top-end bodies.

**Group Stage vs Final Stage.**

- Most "this game" counters keep growing, so Xochi improves the longer the run goes. Take reasonable losses in the first Group rounds for setup.
- Community warning: Take On The Moon's August 2026 tier list called Xochi weak against aggressive early lobbies. Don't fall too far behind on board in Group rounds 1–2.
- In the Final Stage (3 Hearts, draws are safe), Guardians and Taunt walls are good at forcing draws or wins.

## Pairing & Jingle Jack runs

Three of seven factions plus Jingle Jack are active each run (official).

- **Sacrifice is faction-blind.** Mazatl, Wind Splitter and Primordial Unity sacrifice *any* unit, so off-faction or neutral units are valid fodder. Mazatl Sprite and Mazatl Disciple even turn them into Aztecs.
- **Neutral glue:**
  - Thrashing Death Metal gives a Warhorse per faction when **sold**, which also triggers [[relic:Imperial Urn]] and [[relic:Fortune Blade]].
  - [[unit:Sovereign Shakka]] rewards a mixed board.
  - [[hero:Tizoc the Conqueror]] (Kickstart: summon a random Neutral of your Shop Tier and trigger its ability) is a Xochi hero built on neutrals.
- **Careful with Aztec-only payoffs.** [[unit:Momentous Weaver]] and the Coyotl family count *Aztecs* played, [[relic:Sun Medallion]] discounts only Aztecs, and Candy-Cane Soldier converts non-Aztec Shop units. Too many off-faction cards slow the engine.
- **Analysis:**
  - Sell triggers are a second way into Xochi's Urn and Blade relics, so partners whose units want selling fit well.
  - Among faction dealers, Tuck's Pirates (13 cards) and Roni's Elves (10) carry the most Sell abilities, and Jingle Jack has 16.
  - A Brimlet partner competes for the same "throw away" fodder.

## Counters & weaknesses

- **Fast aggression** before Rituals fire (community, see above).
- **Time.** Officially, a Ritual ticks only once per Start Turn. Without accelerators, an [[unit:Altar of Quetzal]] bought late (Ritual 7) may fire once or not at all before the run is decided.
- **Cleave and Flying** reach the back-row Ghost Steppers and Chalchis that hold your scaling.
- **Capture and transform** remove a single 25/25 Guardian. Gulfang's Maw Captures the enemy opposite it.

## Common mistakes

- **Building without both halves of the engine.** arcanerushed's Xochi summary treats a Shop pumper without a cash-in card (or the reverse) as a weak board. Get one of each.
- **Sacrificing your Ritual units by accident.** Keep spare Tier 1s, duplicates and self-sacrificing cards around as fodder, so a Sacrifice never has to take Altar of Quetzal halfway through its countdown.
- **Holding Offering Spells.** They take hand space, and Coyotl and Spear Thrower keep making more.
- **Ignoring row text.** Exorcist and Host buff the *front row*, not the whole board.
- **Not starting Altar of Quetzal early.** Ritual(7) is a long timer without accelerators.

## Sources

- https://wiki.arcanerush.geargames.com/dealer/xochi (official: pool, stats, heroes, Guardians, Paragons, relic rotation)
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Ritual, https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Sacrifice, https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Blood%20Bond (official keyword pages)
- https://wiki.arcanerush.geargames.com/guide/beginner (official: stages, slot order, stat permanence, hand size)
- https://wiki.arcanerush.geargames.com/guide/overhaul-faq (official: relic rotation, 3-of-7 dealers)
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Spells (official: Dealer Spell pool of 18, Clan War and Gauntlet, seasonal change)
- https://arcanerushed.app/dealers/xochi (community: effect text, community tiers, Rituals and Sacrifice play styles, hero notes, positioning)
- https://arcanerushbook.vercel.app (community card mapping credited by arcanerushed)
- https://www.youtube.com/watch?v=4FbbPY8LfnM (Vyper, Grandmaster Aztec guide, 2026-06-21; title and description only)
- https://www.youtube.com/watch?v=itTfHsxVgJs (Take On The Moon tier list, Aug 2026; low-confidence opinion)
- Card-art transcriptions (spells, Traps, Modules, Treasures, Paragons, Guardians): read off the official card images at https://wiki.arcanerush.geargames.com
- Official X account (30 Nov 2026 balance update post, seen via search snippet): https://x.com/ArcaneRushh
