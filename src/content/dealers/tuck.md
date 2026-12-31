---
title: Tuck — Pirate guide
summary: How Tuck's Pirates turn Treasures, Bounties and Plunder counters into permanent board-wide stats, with loadout picks for all 20 slots, heroes, relics and positioning.
order: 7
---

> **Data notes.** Unit names, tiers, rarities, stats, hero texts and keyword definitions come from the official wiki. Unit effect text and every "community tier" come from the community planner at arcanerushed.app, last synced 2026-10-01 against app 2.11.10. Relic rotations are official and current for **December 2026**.

## Identity & how this faction wins

[[dealer:tuck]] is the Pirate dealer (unit ids `SK_9_*`). He has 118 cards in 20 slots, more versions than most dealers (only Gulfang and Xochi have more), partly because he received both the Baewatch (May 2026) and Festival Of Frights (Oct 2026) event cards. The faction runs on a resource loop:

1. **[[kw:Treasure]]** cards are items that you either *get* into your hand or *open* on the spot. The official keyword page shows nine of them: Kraken Rum, Rocco's Anchor, Health Potion, Refreshing Pearl, Pieces of Eight, Treasure Chest, Tortuga's Finest, Captain's Hook and Gilded Compass. The wiki data names the first eight; Gilded Compass appears only as card art. We transcribed every effect from that art (table below).
2. **[[kw:Bounty]]**: "This unit drops a Treasure upon death." Pirates mark enemies, and killing a marked enemy gives you more Treasures.
3. **[[kw:Plunder (X)]]**: "Something happens after X Treasures have been played." Every Treasure you play or open advances all of your Plunder counters at once.
4. **[[kw:Mutiny (X)]]** (Festival Of Frights): something happens after X Pirates have been sold.

The win condition is [[unit:Admiral Booty Bill]] (community tier **S**, Tuck's only S card): *each time an ally's Plunder triggers*, your units gain +3/+3 permanently. Plunder(1) units trigger on every Treasure, so three of them plus Bill turn **one** Treasure into +9/+9 for your whole board.

Community view: arcanerushed lists two Tuck play styles, **Open Treasures** and **Bounties**. Take On The Moon (Aug 2026, low confidence) rated Tuck "50/50": rich in gold but short of late-game carries. Tuck has fewer high-rated cards than Gorm or Saya (community grades: 1 S, 6 A, 17 B), so heroes and engine setup carry more of the load.

## Core keywords

| Keyword | Official meaning | Why it matters for Tuck |
|---|---|---|
| [[kw:Treasure]] | Claimed by Pirates to advance Plunder. | The faction's currency. A Treasure you *get* uses a hand slot; one you *open* resolves at once. |
| [[kw:Baewatch Treasure]] | "Can be claimed by Baewatch Pirates only to enhance their Plunder." | Ten separate Treasures from the Baewatch pack. The official wording suggests only Baewatch Pirates' Plunder counts them; see the relic note below. |
| [[kw:Plunder (X)]] | Fires after X Treasures are played. | Lower X means more triggers. Plunder(1) units are Booty Bill's best partners. |
| [[kw:Bounty]] | The unit drops a Treasure when it dies. | Bounty payoffs pay when a Bounty is *set*, and the drop adds a Treasure on top. |
| [[kw:Mutiny (X)]] | Fires after X Pirates are sold. | The Festival Of Frights sell line. |
| [[kw:Bloodthirst (X)]] | Fires after X enemies die in combat. | Among Pirates, only on [[unit:Cthul-Boo Leviathan]] (some Mortimer Undead use it too). |
| [[kw:Kickstart]] | Fires at the start of combat, in slot order. | Many combat Treasure openers; also what the Dec T5 relic [[relic:Mining Keepsake]] counts. |

### Treasure cards

Effect text below is a **card-art transcription**: the official wiki prints these effects only on the card images, so we read them off the art. A golden copy is roughly twice as strong (twice the stats, Coins or targets).

**Treasures** (any Pirate can claim them for Plunder):

| Treasure | Effect | Golden |
|---|---|---|
| [[unit:Pieces of Eight]] | Gain 1 Coin. | Gain 2 Coins. |
| [[unit:Refreshing Pearl]] | Your next refresh costs 0. | Your next 2 refreshes cost 0. |
| [[unit:Rocco's Anchor]] | Give a random ally +2 DMG. | Give a random ally +4 DMG. |
| [[unit:Health Potion]] | Give a random ally +2 HP. | Give a random ally +4 HP. |
| [[unit:Kraken Rum]] | Give all Pirate allies +1/+1. | Give all Pirate allies +2/+2. |
| [[unit:Tortuga's Finest]] | Get a random Pirate. | Get 2 random Pirates. |
| [[unit:Captain's Hook]] | Steal a random unit in the Shop. | Steal 2 random units in the Shop. |
| Treasure Chest | Get a Golden Treasure Chest. | Get 2 Golden Treasure Chests. |
| [[item:Gilded Compass]] | Make a random unit golden until next turn. | Make 2 random units golden until next turn. |

The data has a second record named Treasure Chest (`Treasure_Chest_Get`) with no art and no text. The Treasure Chest above is the `Treasure_Chest_Get_Gold_Treasure_Chest` card that the official keyword page shows.

**Baewatch Treasures** (Baewatch Pirates only). All ten have [[kw:Fading]], so one left in your hand at the end of the turn is discarded. Most of their buffs last only until next turn. Play them in the shop phase right before combat, not as a stockpile:

| Baewatch Treasure | Effect (all: Fading) | Golden |
|---|---|---|
| [[unit:Banana Split]] | Double a random ally's DMG until next turn. | Triple a random ally's DMG until next turn. |
| [[unit:Cherry Float]] | Give your units +2/+2 until next turn. | Give your units +4/+4 until next turn. |
| [[unit:Choco Taco]] | Give an ally "Death: Deal my DMG to a random enemy." until next turn. | Give an ally "Death: Deal double my DMG to a random enemy." until next turn. |
| [[unit:Coconut]] | Give a random ally +5/+5 until next turn. | Give a random ally +10/+10 until next turn. |
| [[unit:Watermelon Smoothy]] | Give an ally "Death: Gain 2 coins next turn." until next turn. | Give an ally "Death: Gain 3 coins next turn." until next turn. |
| [[unit:Mango Cream]] | Give an ally "Death: Open 2 Treasures." until next turn. | Give an ally "Death: Open 3 Treasures." until next turn. |
| [[unit:Pina Colada]] | Give a random ally Cleave until next turn. | Give 2 random allies Cleave until next turn. |
| [[unit:Tropical Punch]] | Give a random ally Multistrike until next turn. | Give 2 random allies Multistrike until next turn. |
| [[unit:Slushy]] | Trigger a random ally's Plunder ability. | Trigger 2 random ally's Plunder abilities. |
| [[unit:Golden Sundae]] | Make a random ally Golden until next turn. | Make 2 random allies Golden until next turn. |

What the tables tell you (our analysis):

- Ordinary Treasures are small and permanent: +2 DMG, +2 HP, +1/+1 to Pirates, a Coin, a free refresh. Their real value is the Plunder tick each one gives. [[unit:Captain's Hook]] and [[unit:Tortuga's Finest]] also add cards, so they are the best ones to hold for a turn with hand space.
- Baewatch Treasures are big but temporary. [[unit:Golden Sundae]] and [[unit:Banana Split]] spike one fight. [[unit:Mango Cream]] and [[unit:Slushy]] feed the Plunder engine again (Mango Cream opens more Treasures on death; Slushy fires a Plunder ability directly).
- [[relic:Treasure Map#Relic_SK_9_1]] and [[relic:Prohibited Rum#Relic_SK_9_3]] hand out *Baewatch* Treasures, so they need Baewatch Pirates on board to pay off.

## Key units by tier

All versions in a slot share the slot's tier and base stats. You equip one version per slot.

### Tier 1

| Slot (stats) | Version(s) to equip | Community tier | Why it matters |
|---|---|---|---|
| Buccaneer (4/2) | [[unit:Scalawag Buccaneer]] or [[unit:Chortling Buccaneer]] | C | Scalawag sets a Bounty on its target, and Pirates deal +4 damage to Bountied enemies. Chortling opens a Treasure at Kickstart. |
| Scavenger (3/3) | [[unit:Hoarding Scavenger]] or [[unit:Abyssal Scavenger]] | C | Hoarding: Play gets 2 Treasures. Abyssal gets one on Play and buffs 2 allies when sold. |
| Sinbad (3/3) | [[unit:Stalwart Sinbad]] or [[unit:Muscular Sinbad]] | C / D | Stalwart's Plunder(2) gives permanent +3/+3. For Booty Bill, the Plunder(1) Commons/Rares trigger twice as often. |

### Tier 2

| Slot (stats) | Version(s) to equip | Community tier | Why it matters |
|---|---|---|---|
| Ezra (2/4) | [[unit:Ezra Dead-Eye]] or [[unit:Casual Ezra]] | C | Dead-Eye: +4/+1 permanently each time a Bounty is set. Casual opens a Treasure every time it attacks. |
| Bounty Board (4/3) | [[unit:Cursed Bounty Board]] | C | Taunt; Death sets Bounties on 2 enemies (4 when golden). |
| Carp Diem (3/4) | [[unit:Bonanza Carp Diem]] or [[unit:Maxed-Out Carp Diem]] | C / D | Plunder(2) economy: cheaper and stronger next buy, or coins. |
| Penny (2/3) | [[unit:Venture Penny]] | C | End Turn +2/+2 to itself and an ally, repeated per Golden unit on board. |

### Tier 3

| Slot (stats) | Version(s) to equip | Community tier | Why it matters |
|---|---|---|---|
| Deckhand Wrangler (4/5) | [[unit:Cutthroat Deckhand Wrangler]] | C | Plunder(2): get a Pirate (2 uses). Adds Pirates to your hand. |
| Bounty Hunter (2/6) | [[unit:Sugar-Blast Bounty Hunter]] or [[unit:Bloodhound Bounty Hunter]] | B / D | Sugar-Blast: Mutiny(2) gives your units +4/+4 and opens a Treasure (3 uses). Bloodhound sets a Bounty on *every* enemy the first time it takes damage, the widest Bounty source. |
| Dynamax (4/4) | [[unit:Astute Dynamax]] or [[unit:Lookout Dynamax]] | B | Astute: Plunder(1) gives units in its row +3/+3 (golden: all your units +6/+6). Lookout gives +3/+3 permanently to any ally that kills a Bountied enemy. |
| Lockbeak (5/3) | [[unit:Lily-Livered Lockbeak]] or [[unit:Seeker Lockbeak]] | C | Lily-Livered: every Pirate you sell gives allies +3/+2. Seeker sets Bounties at Kickstart, twice with a Golden ally. |

### Tier 4

| Slot (stats) | Version(s) to equip | Community tier | Why it matters |
|---|---|---|---|
| Pilot (5/6) | [[unit:Marauding Pilot]] | A | Plunder(2): your units +3/+3 permanently. A second Plunder payoff beside Bill. [[unit:Twofold Pilot]] (B) instead makes a front-row Pirate's ability trigger twice in combat (1 use). |
| Turncoat (6/4) | [[unit:Lavish Turncoat]] | A | Start Turn and Play: opens a Treasure, repeated per Golden ally. A Treasure every turn with no hand slot used. |
| Tidal (5/7) | [[unit:Sunken Tidal]] | B | Plunder(3): an ally gains Cleave or Multistrike and +4/+4 until next turn. |
| Titan (9/3) | [[unit:Tsunami Titan]] or [[unit:Big Kahuna Titan]] | B | Tsunami: after Pirate allies damage enemies, opens a Treasure and grows (4 uses). Big Kahuna opens a Baewatch Treasure each time a Pirate attacks (5 uses). |

### Tier 5

| Slot (stats) | Version(s) to equip | Community tier | Why it matters |
|---|---|---|---|
| Booty (8/5) | [[unit:Bodacious Booty]] or [[unit:Midas-Touched Booty]] | A / C | Bodacious: Plunder(1) +3/+3 permanently, and it copies any Treasure effect another ally receives. Midas grows +3/+3 per Treasure opened this game, at Kickstart and on Attack. |
| Booty Bill (4/7) | [[unit:Admiral Booty Bill]] | **S** | +3/+3 permanently to your units per ally Plunder trigger. The engine. |
| Zahara (9/6) | [[unit:Zahara Trueshot]] | A | Each Bounty placed gives a Pirate a random keyword and your units +2/+2 permanently. |
| Leviathan (10/6) | [[unit:Staycation Leviathan]] or [[unit:Ferocious Leviathan]] | B / C | Staycation opens 4 Baewatch Treasures at Kickstart (8 golden). Ferocious opens 2 at Kickstart and 2 on Death. |
| Seraphine (7/9) | [[unit:Sun-Kissed Seraphine]] or [[unit:Seraphine Bloodwind]] | A / A | Sun-Kissed: every Treasure opened *in combat* gives your units +4/+4 permanently. Bloodwind: Plunder(1) +3/+3 permanently to a front-row Pirate. |

## Engines & build lines

### 1. Plunder engine (Booty Bill)

- **Core:** [[unit:Admiral Booty Bill]] + as many Plunder(1) units as possible ([[unit:Bodacious Booty]], [[unit:Seraphine Bloodwind]], [[unit:Astute Dynamax]], [[unit:Muscular Sinbad]]) + a steady Treasure supply ([[unit:Lavish Turncoat]], [[unit:Hoarding Scavenger]], [[unit:Lunging Leviathan]]).
- **How it works:** every Treasure played triggers every Plunder(1) unit, and Bill pays +3/+3 per trigger. Plunder(2) and (3) units (Marauding Pilot, Stalwart Sinbad, Sunken Tidal) trigger less often but give larger rewards. Golden Bill doubles the payout to +6/+6 per trigger.

### 2. Combat Treasures (Open Treasures)

- **Core:** [[unit:Sun-Kissed Seraphine]] + combat openers ([[unit:Staycation Leviathan]], [[unit:Chortling Buccaneer]], [[unit:Casual Ezra]], [[unit:Tsunami Titan]], [[unit:Big Kahuna Titan]]) + Treasure-count scalers ([[unit:Midas-Touched Booty]], [[unit:Zahara Quickshot]]).
- **How it works:** opening in combat skips the hand limit and pays Sun-Kissed's +4/+4 per Treasure. Every opening also raises the "Treasures opened this game" counters on the Booty and Zahara versions, which grow through the late game.
- **Baewatch caveat:** Staycation, Big Kahuna and Tubular Turncoat produce *Baewatch* Treasures. Officially those can be claimed only by Baewatch Pirates for Plunder. Sun-Kissed's +4/+4 triggers on opening any Treasure in combat, but whether a Baewatch Treasure advances a non-Baewatch Plunder counter (Booty Bill's partners) isn't documented. Test it in game before relying on it.

### 3. Bounties

- **Core:** [[unit:Zahara Trueshot]] + [[unit:Bloodhound Bounty Hunter]] or [[unit:Cursed Bounty Board]] + [[unit:Ezra Dead-Eye]] / [[unit:Booty Hunter]] + [[unit:Lookout Dynamax]].
- **How it works:** Bounty payoffs fire when a Bounty is *set*, so wide Bounty sources (Bloodhound marks every damaged enemy, Cthul-Boo marks 2 enemies at Kickstart and repeats that for each Pirate sold this turn) trigger Zahara Trueshot many times. Bountied enemies also drop Treasures when they die, which feeds line 1. [[unit:Zahara Niceshot]] and [[unit:Zahara Deadshot]] punish a fully marked enemy board.
- Older Warlockmomo advice (pre-overhaul): Bounty cards do well against summon-heavy boards, because more enemy bodies mean more Bounties.

### 4. Sell / Mutiny churn (this guide's analysis)

- **Pieces:** [[unit:Lily-Livered Lockbeak]], [[unit:Sugar-Blast Bounty Hunter]], [[unit:Pie-rates Booty]], [[unit:Broker Booty Bill]], [[unit:Ghost's Fiddler Hook]], [[unit:Jeweler Turncoat]], [[unit:Tidal Flash-Sale]], [[unit:Blacklisted Bounty Board]].
- **How it works:** cheap Pirates bought and sold each turn trigger Mutiny counters and Lockbeak's board buff, and Broker or Pie-rates buff the Pirates in the shop. arcanerushed doesn't list it as a play style. Treat it as an option for when Festival Of Frights cards are in your loadout, not a proven meta line.

### Golden sub-theme (all lines)

[[hero:Frostgild]] (S) rewards having any Golden unit on board. [[unit:Lavish Turncoat]], [[unit:Venture Penny]] and [[unit:Seeker Lockbeak]] repeat per Golden ally, and [[unit:Plundered Booty]] makes a different ally Golden until next turn on Plunder(3) (2 uses).

## Best heroes

Official hero texts; community tiers from arcanerushed.

| Rank | Hero | Community tier | Why |
|---|---|---|---|
| 1 | [[hero:Frostgild]] | **S** | End Turn: +6/+6 to your allies while a Golden unit is on board. The top-rated hero for Tuck. Get a triple early. |
| 2 | [[hero:Lieutenant Sam]] | A | Once per game, Discover a Golden unit. Turns Frostgild-style bonuses on right away. |
| 3 | [[hero:Captain Brownbeard]] | A | Each shop upgrade makes your next 2 refreshes free. Good for finding Bill and the Plunder(1) units. |
| 4 | [[hero:Gideon]] | A | Kickstart: summons a 1/1 Taunt copy of a random ally. An extra body for board-wide buffs, and a free Taunt. |
| 5 | [[hero:Fisherman John]] | A (Common) | +1 coin the first time you play a Golden unit each turn. |
| Watch | [[hero:Doctor Endus]] | A | 0-cost active: until next turn, the chosen ally's Death creates one Triggered Doggo per shop tier you have reached, and its DMG is divided at random across those Doggos. It is the only Season 10 hero id (Commander_S10_1), so it may be a preview that isn't live yet. |
| Line pick | [[hero:Cutlass Crowe]], [[hero:Bonnie "Maid" Riley]] | C | arcanerushed's suggested heroes for both lines: a Kickstart Bounty, and Multistrike on your left-most unit. |

## Relics worth taking

**December 2026** rotation for Tuck:

| Tier | Relic | Effect (EPIC level) | Verdict |
|---|---|---|---|
| T2 | [[relic:Treasure Map#Relic_SK_9_1]] (Tuck signature version) | Get a Baewatch Treasure, then one more at the start of each turn. | A Treasure every turn, but a *Baewatch* one (see the caveat above). Best with the Baewatch Pirates (Bodacious Booty, Sun-Kissed Seraphine, Staycation Leviathan). The other relic named Treasure Map gives 4 normal Treasures. |
| T3 | [[relic:Headhunter's Medal]] | +3 coins each time you upgrade the shop. | Plain economy. Vyper's tip 7 is to take economy relics whenever you can. |
| T4 | [[relic:Prohibited Rum#Relic_SK_9_3]] | Get 2 Baewatch Treasures per Neutral you sell this turn (4 per turn). | Pairs with cheap Jingle Jack neutrals; listed in both community lines. Watch your hand space. |
| T5 | [[relic:Mining Keepsake]] | After 8 Kickstarts, your first Kickstart each combat triggers again. | Put your best Kickstart Pirate (Staycation Leviathan, Chortling Buccaneer) first in slot order. |

Earlier rotations also offered [[relic:Golden Hook]], [[relic:Captain Shark]], [[relic:Candy Apple]] (first refresh each turn free), [[relic:Hell's Bells]] (selling gives +4/+2 to your units) and [[relic:Rocco's Dagger#Relic_SK_9_5]].

## Spells

Spells belong to no dealer, and dealer spells are not part of standard runs. The official wiki says: "Spells are used in both Clan War and Gauntlet. All players share a pool of 18 spells, which changes each season." The official Clan War guide adds: "You can use Dealer Spells during Prep Runs; 1 Spell draw every other turn for up to 6 Spells total." The official rotation data has changed that pool weekly since June 2026. The spell combos on the Combos page (badged "Clan War & Gauntlet only") are for those modes, and the standard-run game plans here don't depend on them. The pools for weeks 1 to 3 of December 2026 include an EPIC spell named [[spell:Tuck's Last Shot]]. Its card-art text reads "The next time you would lose a heart, prevent it and get 3 Coins." Despite the name, it is a dealer spell like the others, so you only draw it in Clan War prep runs and Gauntlet; it is a one-time save in a fight that would cost you a heart.

Inside a run Tuck produces **Coin Spells** ([[unit:Menacing Carp Diem]], [[relic:Buccaneer’s Grip]]) and many Treasures. Both take hand slots, and the hand holds 6 cards; anything you receive while it is full is destroyed. [[unit:Peeping Dynamax]] is the only card that opens its Treasures automatically when your hand is full. Play Treasures the turn you get them.

## Positioning

- **Go wide.** Bill, Marauding Pilot and Sun-Kissed buff *your units*, so six bodies get the most from each trigger. The side with more units also attacks first.
- **Front row (1–3):** Taunt soakers ([[unit:Cursed Bounty Board]], [[unit:Ruthless Bounty Hunter]]). With [[unit:Twofold Pilot]], put the Pirates whose combat abilities you want doubled in the front row too. [[unit:Seraphine Bloodwind]] only buffs front-row Pirates.
- **Back row:** keep [[unit:Admiral Booty Bill]] (4/7) and other Plunder engines alive behind the front row. arcanerushed also suggests the back row for [[unit:Zahara Soakshot]] and calls it Ranged, but the official data shows no Ranged keyword on it; its damage comes from its Treasure-count ability, so it doesn't need to attack.
- **Slot order:** Kickstarts fire 1→6, so put Treasure openers before scalers that check "Treasures opened" at Kickstart ([[unit:Midas-Touched Booty]], [[unit:Zahara Quickshot]]).
- **Bodacious exception (community tip):** if Treasures have handed [[unit:Bodacious Booty]] Death effects, a Taunt on it makes it die early, which is what sets those effects off.

## Game plan

**Early (T1–T2).** Treasure makers and Bounty setters. Hoarding or Abyssal Scavenger and a Carp Diem give economy. [[hero:Captain Brownbeard]] or [[hero:Fisherman John]] smooth the start. Don't over-collect Treasures in hand; play them.

**Mid (T3–T4).** Add Plunder(1) units and a T4 payoff ([[unit:Marauding Pilot]] or [[unit:Lavish Turncoat]]). Aim for a Golden unit if you have Frostgild. Take Headhunter's Medal for upgrade tempo.

**Late (T5).** [[unit:Admiral Booty Bill]] first, then Sun-Kissed Seraphine or Zahara Trueshot, depending on whether you have more combat openers or more Bounty setters.

**Group Stage vs Final Stage.** Tuck starts slowly, so expect a few lost points early in the Group Stage while the engine comes together. Top 4 of 8 advance on points. In the Final Stage only losses cost hearts. A board growing by double digits per turn gets stronger each round, but you have to survive the rounds until Bill is online.

## Pairing & Jingle Jack runs

- **Board-wide payoffs work for any faction:** Bill, Marauding Pilot, Sun-Kissed Seraphine and Zahara Trueshot buff *your units*, not only Pirates. Many smaller Pirate buffs (Lockbeak, Seraphine the Generous, Surging Titan) are Pirate-only.
- **Jingle Jack is a real partner:** [[relic:Prohibited Rum#Relic_SK_9_3]] pays per *Neutral* sold, so buying and selling cheap neutrals becomes Treasure income. [[unit:Thrashing Death Metal]] (sell for a Warhorse per faction on board) also likes a sell-heavy turn. [[unit:Double-Trouble Bjorn]] doubles Death effects such as Ferocious Leviathan and Cursed Bounty Board, though a balance video says some Bjorn card was nerfed.
- **Hand-space clash with Saya:** [[dealer:saya]] also wants your 6 hand slots. With both active, prefer Tuck cards that *open* over cards that *get*.
- **Golden-friendly partners:** any faction whose units you triple quickly turns on Frostgild.

## Counters & weaknesses

- **Slow start.** Tuck's T1–T2 cards have low community ratings (mostly C/D). Without Bill or a T4 payoff the stats lag.
- **Bounty needs kills.** Enemies with Revive, Barrier or heavy Taunt delay the deaths that drop Treasures.
- **Engine target.** Bill has 4/7 base stats. Flying, Overwhelm spill or splash that reaches the back row can kill it before the Plunder triggers arrive.
- **Hand overflow** destroys Treasures you receive while the hand is full.

## Common mistakes

- Taking Plunder(2)/(3) versions over Plunder(1) when you plan to play Booty Bill. Trigger count beats size per trigger.
- Holding Treasures for later. Plunder counts *played* Treasures.
- Taking Baewatch Treasure sources without Baewatch Pirates, given the official "Baewatch Pirates only" wording.
- Leaving the board at 4–5 units when the payoffs buff "your units".
- Picking [[hero:Frostgild]] without a plan to make a Golden unit (triples, [[hero:Lieutenant Sam]], [[unit:Plundered Booty]]).

## Sources

- https://wiki.arcanerush.geargames.com/dealer/tuck
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Treasure
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Baewatch%20Treasure
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Bounty
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Plunder
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Mutiny%20%28X%29
- https://wiki.arcanerush.geargames.com/guide/beginner
- https://wiki.arcanerush.geargames.com/guide/overhaul-faq
- https://arcanerushed.app/dealers/tuck
- https://arcanerushed.app/
- https://arcanerushbook.vercel.app
- https://www.youtube.com/watch?v=itTfHsxVgJs (Take On The Moon tier list, Aug 2026)
- https://www.youtube.com/watch?v=Cgld7jjD6w4 (Warlockmomo Pirates gameplay, pre-overhaul)
- https://www.youtube.com/watch?v=4gRHhKNINZA (Vyper balance update)
- https://www.youtube.com/watch?v=OkQWhziFjZs (Vyper, 10 tips)
- Card-art transcriptions (spells, Traps, Modules, Treasures, Paragons, Guardians): read off the official card images at https://wiki.arcanerush.geargames.com
