---
title: Combos & matchups
summary: How combos work, the strongest combo for every Dealer, the 20 best combos in the game, the best coin engines, the neutral pieces that power many Dealers, the Clan War and Gauntlet spell pieces, the best faction pairings for the 3-of-7 draw, and who beats whom in Season 10.
order: 7
---

> **As of Season 10 (January 2027; relic rotation `Relic_Seasonal_Jan`, spell rotation `Spell_Seasonal_Jan_w1`).**
>
> **Dealer Spells are Clan War and Gauntlet only.** A standard ranked run never draws one (official: "Spells are used in both Clan War and Gauntlet"; see [which modes use Dealer Spells](/guides/heroes-relics-spells#which-modes-use-dealer-spells)). Every Dealer Spell mention on this page is labelled (Clan War/Gauntlet). Spells that cards create (Coin Spells, Brews, Treasures, Focus Spells, Offerings, relic spells) work in every run.
>
> Every effect quoted below is the card's exact text from the site's data. The rankings, ratings and matchup scores are **our analysis** of that text, not official data. Where the order of two triggers, or a rule, isn't confirmed, we say so. For each Dealer's full combo list, see the [Combos page](/combos) and the Dealer pages. For every pairwise matchup, see the [Matchups page](/matchups).

## How combos work in Arcane Rush

A combo is two or more cards where one card's event fires another card's payoff. Arcane Rush has no mana and no card draw. A combo is built from **triggers** that fire at fixed moments, so knowing exactly when each trigger fires is most of the skill.

### Trigger types

| Trigger | When it fires (official keyword text) | Are the stats kept? | Example enabler → payoff |
|---|---|---|---|
| [[kw:Play]] | "when you play this unit from your hand" | Yes. Recruit Phase gains are permanent | [[unit:Whetstone Armsbearer]]: each Play buffs your Orcs and grows the next copy |
| [[kw:Start Turn]] / [[kw:End Turn]] | start / end of your Recruit turn | Yes | [[unit:Harmonic Astrolabe]], [[unit:Overcharged Voltara]] |
| [[kw:Sell]] | when you sell the unit | Yes | [[unit:Thrashing Death Metal]] → [[unit:Warhorse]] |
| [[kw:Kickstart]] | "at the start of Combat", in slot order 1 → 6 | Only if the card says "permanently" | [[unit:Uruk Captain]] hands out [[kw:Multistrike]] and [[kw:Rage]] |
| [[kw:Attack]] | "the moment before this unit attacks" | Only if "permanently" | [[unit:Frolicking Double Trouble]]: "Multistrike. Attack: Give your Orcs +4/+2 permanently." |
| [[kw:Death]], [[kw:Avenge (X)]], [[kw:Hurt]], [[kw:Survive]], [[kw:Slay (X)]] | during combat, as units die, take damage or survive hits | Only if "permanently" | [[unit:Madame Ghoulish]], [[unit:Rhino Ravager]] |
| [[kw:Ongoing]] | "while this unit is on the board" | Depends on the text | [[unit:Cheerer's Union]], [[unit:Shuriken Savant]]. Each needs to be **alive** when the event happens |
| Faction counters | [[kw:Cheers]], [[kw:Focus]], [[kw:Plunder (X)]], [[kw:Ritual]], [[kw:Heckle]], [[kw:Combo]], [[kw:Discarded]], [[kw:Dragon Jam (X)]], [[kw:Channel (X)]] | Depends on the text | Each Dealer's engine is built on its own counter |

The official rules give two ordering facts that decide many combos:

- **Kickstart and End Turn resolve in slot order 1 → 6**, the same order as attacks. A counter must be filled **before** the payoff reads it. For example, [[unit:Dromlim Smash]]'s "End Turn: Gain +5/+5 for each Cheers triggered this turn" should sit in a later slot than the units that give Brews at End Turn.
- **Stats gained in combat disappear** unless the text says "permanently". [[unit:Tyrranical Tul'Rag]] ("When an Orc attacks, give all allies +12/+4") wins the fight it is in. [[unit:Taskmaster Tul'Rag]] ("End Turn: Give your Orcs +7/+4 for each attack your units made last combat") makes every later fight easier. They are versions of the **same unit slot**, so you equip only one of them (see below).

### Enabler vs payoff

- An **enabler** makes events: Brews, Treasures, Focus Spells, deaths, summons, attacks or sacrifices.
- A **payoff** turns each event into stats or coins.
- A **multiplier** makes each event count more than once: [[unit:Toastmaster Thorim]] ("Your Brews played from hand are played twice"), [[unit:Double-Trouble Bjorn]] ("Your Death abilities trigger twice in combat. (5 left!)"), [[unit:Rampant-Ref Dodo]], [[unit:Costume-Winner Soothsayer]] ("Attack and Slay abilities trigger twice. (3 left!)"), [[unit:Recursive Fizzlewick]] and [[unit:Unifying Swordmaster]].

The value of a combo is roughly **events × payoffs × multipliers**. One payoff fed by four enablers usually beats four payoffs fed by one enabler. That is why the best engines below are built around one big payoff (Cheerer's Union, Admiral Booty Bill, Harmonic Astrolabe) with every other slot making events for it.

### One version per slot: combos are a loadout decision

Each Dealer has 20 unit slots, and you equip **one card version per slot**. A combo can never use two versions of the same slot at once. Many strong combos are built on **one side** of a slot, while a different combo wants the other version, so you have to choose before the run starts. These are the forks that matter most:

| Dealer | Same slot, pick one | What you are choosing |
|---|---|---|
| [[dealer:thunk]] | [[unit:Tyrranical Tul'Rag]] / [[unit:Taskmaster Tul'Rag]] | Burst inside one fight vs permanent stats per attack |
| [[dealer:thunk]] | [[unit:Frolicking Double Trouble]] / [[unit:Escaping Double Trouble]] | Permanent Orc buff per swing vs spreading keywords |
| [[dealer:gulfang]] | [[unit:Salty Sore Loser]] / [[unit:High-Pitch Sore Loser]] / [[unit:Extremely Sore Loser]] / [[unit:Bountiful Sore Loser]] | Devour turn vs summon count vs one Flying carry vs kill payoff |
| [[dealer:gulfang]] | [[unit:Funkadelic Noxious Drake]] / [[unit:Greedy Noxious Drake]] | Death summons vs a sell for coins |
| [[dealer:tuck]] | [[unit:Lunging Leviathan]] / [[unit:Staycation Leviathan]] | Shop Treasures for the Plunder chain vs combat Baewatch opens |
| [[dealer:tuck]] | [[unit:Sun-Kissed Seraphine]] / [[unit:Seraphine Bloodwind]] | Same fork as above |
| [[dealer:barmund]] | [[unit:Grand Heist Grifter]] / [[unit:Penny-Pinching Grifter]] | 3 free units vs 3 Coins |
| [[dealer:mortimer]] | [[unit:Madame Ghoulish]] / [[unit:Doyenne Ghoulish]] | Undead-only Death stack vs buffing any summon (best for cross-faction) |
| [[dealer:mortimer]] | [[unit:Zombie Summoner]] / [[unit:Review-Bombed Summoner]] | Zombie Hurt ladder vs Madame setup |
| [[dealer:mortimer]] | [[unit:Riptide Bulwark]] / [[unit:Riptide Reaver]] | Hurt bank vs Avenge bank |
| [[dealer:gorm]] | [[unit:Volley Yeti Huckster]] / [[unit:Knee Slide Yeti Huckster]] | Survive sweep at Kickstart and on every attack vs on Death |
| [[dealer:gorm]] | [[unit:Rhino Ravager]] / [[unit:Riderless Rhino]] | Permanent DMG to all vs permanent +3/+3 that grows each turn |
| [[dealer:elyra]] | [[unit:Harmonic Astrolabe]] / [[unit:Core-Crystal Astrolabe]] | Wide End Turn buff vs +10/+10 per cast on one unit |
| [[dealer:elyra]] | [[unit:Starbound Zephyr]] / [[unit:Astral Zephyr]] | One giant carry vs a Kickstart copy of a carry |
| [[dealer:fiddle]] | [[unit:Rampant-Ref Dodo]] / [[unit:Apex Dodo]] | Heckle re-triggers vs a Reviving Trap |
| [[dealer:fiddle]] | [[unit:Overhead Outrider]] / [[unit:Chant-Charged Outrider]] | Permanent End Turn payout vs in-combat payout |
| [[dealer:xochi]] | [[unit:Sacrificial Chalchi]] / [[unit:Beach Bod Chalchi]] | +6/+6 per sacrifice vs Start Turn scaling with the game count |
| [[dealer:saya]] | [[unit:Nightclaw Posse]] / [[unit:Pouncing Nightclaw]] | Summon count vs ally-death count (best with Mortimer) |
| [[dealer:mimi]] | [[unit:Wrenching Outmaneuver]] / [[unit:Grit & Grind Outmaneuver]] | Module payoff vs Module bank for [[unit:Bro Over 9000]] |
| [[dealer:jingle_jack]] | [[unit:Thrashing Death Metal]] / [[unit:Death Metal Pays]] | Sell for Warhorses vs Death for 4-coin Warhorses |
| [[dealer:jingle_jack]] | [[unit:Double-Trouble Bjorn]] / [[unit:Booker Bjorn]] / [[unit:Bloodbound Bjorn]] | All Death abilities twice vs one ally vs a copy |
| [[dealer:jingle_jack]] | [[unit:Sovereign Shakka]] / [[unit:Vengeful Shakka]] / [[unit:Overseer Shakka]] | Multi-faction End Turn buff vs stealing enemy Taunt |
| [[dealer:jingle_jack]] | [[unit:Unity Unleashed]] / [[unit:Charging Unity]] | 3 Coins a turn vs Taunt + Revive |

Rule of thumb: equip the version that serves **your main engine**, even when the other version is the stronger card on its own. A strong card in the wrong slot breaks the combo.

### Golden breakpoints

Three copies merge into a Golden that keeps the stats of the 2 strongest copies and gets the **golden effect** (official). For some engine pieces the golden effect is much more than double. Plan your triples around these units:

| Unit | Normal | Golden | Why it matters |
|---|---|---|---|
| [[unit:Uruk Captain]] | "Give Orc allies **in my row** Multistrike and Rage" | "Give Orc allies Multistrike and Rage" | The row limit is gone, so every Orc swings twice |
| [[unit:Redfang Rager]] | "+4/+4 permanently … Rage to Orc allies in my row" | "+8/+8 permanently … Rage to Orc allies" | Back-row Orcs get Rage too |
| [[unit:Toastmaster Thorim]] | Brews played twice | Brews played three times | 6 Brews become 18 Cheers |
| [[unit:Recursive Fizzlewick]] | Recast 3 times | Recast 6 times | Doubles the Starbound carry |
| [[unit:Staycation Leviathan]] | Open 4 Baewatch Treasures | Open 8 | Doubles [[unit:Sun-Kissed Seraphine]]'s payout |
| [[unit:Volley Yeti Huckster]] | Trigger all Survive abilities | "(twice)" | Every Survive payoff fires twice per trigger |
| [[unit:Bro Over 9000]] | +4/+4 per unit and Module | "+4/+4 (twice)" | Doubles the Module cash-out |
| [[unit:Playday Oracle]] | Sacrifice and copy once | "(Twice)" | 2 sacrifices and 2 Paragons per turn |
| [[unit:Strongarm Flexer]] | "(1 left!)" | "(2 left!)" | 2 free faction refreshes per turn |
| [[unit:Metalhead Emberclaw]] | Summon and devour 1 Dragon | 2 | 2 summons and 2 devours from a Tier 1 slot |

### Discovering Tier +1

When you deploy a Golden you get a [[spell:Triple Reward]]: "Discover a unit of your current Shop Tier +1." This is the cheapest way to reach a payoff a whole tier early:

- **Triple a cheap core unit at Tier 4 to Discover a Tier 5 payoff.** Examples: [[unit:Whetstone Armsbearer]] into [[unit:Tyrranical Tul'Rag]], [[unit:Waylayer Lotus]] into [[unit:Nightclaw Posse]], [[unit:Masquerading Spiders]] into [[unit:Madame Ghoulish]], [[unit:Hoarding Scavenger]] into [[unit:Admiral Booty Bill]]. A Discover shows 3 options, so the payoff you want is likely but not certain.
- **Golden makers.** [[unit:Castigating Noble]] ("Play: Make a random Tier 1-3 ally Golden"), Thunk's [[relic:Ring of Power]] (not in the January 2027 rotation; "Start Turn: If total team DMG is above 100, discover a Golden unit") and, in Clan War and Gauntlet only, the dealer spell [[spell:Anvil of Fates]]. Whether a unit made Golden on the board also counts as "deployed" for the Triple Reward isn't confirmed.
- **Golden-count payoffs.** Tuck's hero [[hero:Frostgild]] ("End Turn: Give your ally units +6/+6 if you have a Golden unit on the board") turns your first Golden into +6/+6 for every ally on every turn.

## The strongest combo per dealer

"Online" is the shop tier where the combo first works, with the usual turn range from the combo data. Pieces marked "or" share a slot.

| Dealer | Combo | Core pieces | Online | What it does |
|---|---|---|---|---|
| [[dealer:barmund]] | Open Tab | [[unit:Benevolent Protector]], [[unit:Toastmaster Thorim]], [[unit:Cheerer's Union]], an uncapped Cheers unit ([[unit:AWOL Warcrier]] or [[unit:Ruffled Rock Bouncer]]) | Half at Tier 4 (turns 6–7), full at Tier 5 | Benevolent fills your hand with [[spell:Brew]]s each Start Turn. Thorim plays each one twice, and each Cheers is +5/+5 to every unit from Cheerer's Union. Up to +60/+60 a turn |
| [[dealer:brimlet]] | Mild Cheese Factory | [[unit:Mild Gorgon Zola]], [[unit:Balrock the Fallen]], [[unit:Expressive Imp Poster]], self-returning fodder ([[unit:Hardented Wrath]], [[unit:Trivela Chainbreaker]], [[unit:Compounding Devilkin]]) | Tier 5 (turns 8+) | "When a unit is discarded, give your units +6/+6." Balrock discards 3 and Expressive 1 every End Turn: +26/+26 to every unit per turn |
| [[dealer:elyra]] | Harmonic Chorus | [[unit:Harmonic Astrolabe]] plus Focus units with **different** spells ([[unit:Draconic Scribe]], [[unit:Lotus-Cutting Herbalist]], [[unit:Whirling Conjurer]], [[unit:Starbound Zephyr]]) | Tier 4 (turns 6–8) | "+12/+12. Repeat for each unique Focus Spell you cast this turn." 5 unique casts = +72/+72 to every unit, every turn |
| [[dealer:fiddle]] | Heckle Storm | [[unit:Delirious Duo]], [[unit:After-You Straggler]], [[unit:Rampant-Ref Dodo]], [[unit:Overhead Outrider]], Taunt Trap makers | Duo at Tier 4, full at Tier 5 | Every enemy attack fires every [[kw:Heckle]](1) unit for **permanent** stats. Outrider pays "+9/+1 for every Heckle triggered last combat" |
| [[dealer:gorm]] | Volley Ravager Burst | [[unit:Volley Yeti Huckster]], [[unit:Rhino Ravager]], [[unit:Cold as Ice Queen]], [[unit:Peerless Protector]] | Tier 4 (turns 6–8) | Volley fires every Survive at Kickstart and before each of its attacks. With 5 Survive allies, each Ravager trigger is +30 DMG permanently to every unit |
| [[dealer:gulfang]] | The Voltara Feast | [[unit:Overcharged Voltara]], [[unit:Salty Sore Loser]], [[unit:Hatchling Doubler]], [[unit:Righteous Rong]], [[hero:Slythor the Feastmaster]] | Tier 5 (turns 8–10) | "+11/+11 for each unit devoured this turn." A 4–5 devour turn is +44/+44 to +55/+55 to every unit |
| [[dealer:jingle_jack]] | Death Doubler | [[unit:Double-Trouble Bjorn]] plus your faction's Death units | Tier 5 | Every Death ability fires twice for 5 triggers. Strongest with Mortimer, Saya, Gulfang and Fiddle |
| [[dealer:mimi]] | Wrenching Module Factory | [[unit:Wrenching Outmaneuver]], [[unit:Collab Lass]], [[unit:Scrapped Madcap]], [[unit:Captain Handy]], [[unit:Captain Sparks McFly]] | Tier 4 (turns 6–8) | "When you give a Module to a Gnome, give Gnomes +2/+2 permanently." About 5 Modules a turn = +10/+10 to every Gnome |
| [[dealer:mortimer]] | Zombie Hurt Ladder | [[unit:Zombie Frightful Baggins]], [[unit:Zombie Shelob Syphi]], [[unit:Riptide Bulwark]], [[unit:Zombie Fishman II]], [[unit:Zombie Summoner]] | Tier 5 (Shelob) | Baggins hits your own Undead at Kickstart and on Death. Each hit gives Shelob's row +5/+5 permanently (+10/+5 for Zombies) |
| [[dealer:roni]] | Recall Chain | [[unit:Unifying Swordmaster]], [[unit:Recaller Lyrielle]], [[unit:Echo Weaver]], [[unit:Faelan Twinspell]], [[unit:Triumphant Archivist]] | Tier 4, peaks at Tier 5 | Lyrielle returns Unifying to hand every Start Turn. Each replay forces every Combo and gives +3/+3 per Combo |
| [[dealer:saya]] | Summon Storm | [[unit:Shuriken Savant]], [[unit:Nightclaw Posse]], [[unit:Waylayer Lotus]], [[unit:Straw Hat Outcast]], [[unit:Purr-fect Phantom]] | Tier 4 (Savant), full at Tier 5 | Each Ninja summoned in combat: +6/+6 permanently to allies (Savant), then +8/+8 per summon at End Turn (Posse) |
| [[dealer:thunk]] | Whetstone Snowball into Tyrant's Drumbeat | [[unit:Whetstone Armsbearer]], [[unit:Uruk Captain]], [[unit:Redfang Rager]], [[unit:Frolicking Double Trouble]], then [[unit:Tyrranical Tul'Rag]] or [[unit:Taskmaster Tul'Rag]] | Tier 2–3 spike, Tier 5 finisher | The earliest engine in the game. Permanent Orc stacking from Tier 2, Multistrike + Rage from Tier 3 |
| [[dealer:tuck]] | Admiral's Plunder Chain | [[unit:Admiral Booty Bill]], 4 Plunder(1) units ([[unit:Muscular Sinbad]], [[unit:Astute Dynamax]], [[unit:Bodacious Booty]], [[unit:Seraphine Bloodwind]]), [[unit:Lunging Leviathan]] | Tier 5 (turns 8–10) | Each [[kw:Treasure]] fires 4 Plunders, and Bill gives +3/+3 permanently per Plunder: +12/+12 to every unit per Treasure |
| [[dealer:xochi]] | Ritual(1) Cascade | [[unit:Mazatl Sprite]], [[unit:Flowing Ameyalli]], [[unit:Gift-Knitting Bloodblade]], [[unit:Floating Ghost Stepper]], later [[unit:Sacrificial Chalchi]] and [[unit:Primordial Exorcist]] | Core at Tier 2 (turns 3–5), peaks at Tier 5 | A [[kw:Sacrifice]] lowers every Ritual by 1, so every Ritual(1) unit fires on every sacrifice. Ghost Stepper gives +2/+2 to your units per Ritual fired |

## Top 20 combos in the game

**How we ranked them:** (1) the size of the **permanent** payoff per turn, (2) how early it comes online, (3) how few pieces it needs, and (4) how hard it is to stop. Shop-phase engines rank high because nothing in combat can interrupt them. This is our judgment from the card text, not a community vote.

1. **Harmonic Chorus** ([[dealer:elyra]]). [[unit:Harmonic Astrolabe]] + one Focus unit per **different** spell. N unique casts give (N + 1) × +12/+12 to every unit each End Turn, so 5 uniques = +72/+72 (Golden: +24/+24 per step). It is shop-phase, so combat can't stop it, and it is online at Tier 4. Duplicate spells add nothing.
2. **Heckle Storm** ([[dealer:fiddle]]). [[unit:Delirious Duo]] ("Heckle(1): Give your units +6/+3 permanently"), [[unit:After-You Straggler]] and [[unit:Rampant-Ref Dodo]] fire on every enemy attack, and [[unit:Overhead Outrider]] adds "+9/+1 for every Heckle triggered last combat". The harder the opponent attacks, the bigger you get, even in fights you lose.
3. **Open Tab** ([[dealer:barmund]]). [[unit:Benevolent Protector]] ("Start Turn: Fill your hands with Brews") + [[unit:Toastmaster Thorim]] + [[unit:Cheerer's Union]], with every Brew going to an uncapped Cheers unit. 6 Brews × 2 = 12 Cheers = +60/+60 to every unit per turn. Capped units ("(1 left!)") stop firing early, so aim the Brews at uncapped ones.
4. **Admiral's Plunder Chain** ([[dealer:tuck]]). [[unit:Admiral Booty Bill]] + 4 Plunder(1) units. Buy [[unit:Lunging Leviathan]] ("Play: Get 3 Treasures. Sell: Get 3 Treasures"), play it, play the 3 Treasures, sell it and play 3 more: 6 Treasures × +12/+12 = about +72/+72 to every unit, for 2 coins net (buy 3, sell back for 1).
5. **Volley Ravager Burst** ([[dealer:gorm]]). [[unit:Volley Yeti Huckster]] + [[unit:Rhino Ravager]] ("Kickstart and Survive: Give your units +6 DMG permanently for each ally with Survive"). With 5 Survive allies, Kickstart alone gives +60 to +90 DMG permanently to every unit, and every Volley attack adds +30 more. Both pieces are Tier 4.
6. **The Voltara Feast** ([[dealer:gulfang]]). [[unit:Overcharged Voltara]] + devourers. [[unit:Salty Sore Loser]] played into a row with 2 fodder units is 2 devours, [[unit:Hatchling Doubler]] is 1 (and 2 Coin Spells if it ate a Dragon), and [[unit:Righteous Rong]] eats at End Turn. At +11/+11 per devour that is about +44/+44 to every unit per feast turn. Put Rong in an earlier slot than Voltara.
7. **Whetstone Snowball** ([[dealer:thunk]]). [[unit:Whetstone Armsbearer]] ("+4/+4 permanently and increase this by +3/+3 everywhere") from Tier 2, then [[unit:Redfang Rager]] (+4/+4 permanently every Kickstart), [[unit:Frolicking Double Trouble]] and [[unit:Grimsnout Packleader]] (+2/+2 per Orc at End Turn, +12/+12 with 6 Orcs). It has the best Group Stage curve in the game.
8. **Tyrant's Drumbeat** ([[dealer:thunk]]). [[unit:Uruk Captain]] gives its row Multistrike and Rage, and [[unit:Tyrranical Tul'Rag]] gives all allies +12/+4 per Orc attack. Nine Orc attacks in the first cycle is +108/+36 to every ally. It only lasts the fight, so it ranks below permanent engines. Put Orcs **without** native Multistrike next to the Captain.
9. **Mild Cheese Factory** ([[dealer:brimlet]]). [[unit:Mild Gorgon Zola]] + [[unit:Balrock the Fallen]] + [[unit:Expressive Imp Poster]]: 4 discards per End Turn = +26/+26 to every unit per turn. Self-returning fodder keeps the hand stocked. Golden Mild doubles it.
10. **Zombie Hurt Ladder** ([[dealer:mortimer]]). [[unit:Zombie Frightful Baggins]] ("Kickstart and Death: Deal 1 DMG to your units, then give them +2 DMG") turns every Undead hit into a [[unit:Zombie Shelob Syphi]] trigger (+5/+5 permanently to its row, +10/+5 for Zombies) and a [[unit:Riptide Bulwark]] trigger (+2/+6 permanently). Shelob's payout reaches **its row only**, so build that row first.
11. **Summon Storm** ([[dealer:saya]]). [[unit:Shuriken Savant]] (+6/+6 permanently to allies per Ninja summoned in combat) and [[unit:Nightclaw Posse]] (+8/+8 per summon at End Turn), fed by [[unit:Waylayer Lotus]] (Kickstart **and** Death summons) and [[unit:Purr-fect Phantom]] (summons itself from hand). 4 summons = +24/+24, then +32/+32. Leave free slots: summons need space.
12. **Blood Price** ([[dealer:xochi]]). [[unit:Crimson Tonalli]] ("Kickstart: Give your units +10/+10 for each unit you sacrificed this game") and [[unit:Beach Bod Chalchi]] (+3/+3 to allies at Start Turn for each one, kept). Cheap counter food: [[unit:Devoted Spear Thrower]] ("Play: Sacrifice me and gain 1 Coin"). 10 sacrifices = +100/+100 at every Kickstart.
13. **Round on the House** ([[dealer:barmund]]). [[unit:Grand Vaultkeeper]] (1 Brew to your units every End Turn) + [[unit:Gunnar Copperhammer]] (2 more) + [[unit:Cheerer's Union]] + [[unit:Dromlim Smash]]. Every unit gets 3 Brews a turn, so every uncapped Cheers unit fires 3 times. It doesn't depend on your hand, so it pairs with Open Tab.
14. **Encore Factory** ([[dealer:gulfang]]). [[unit:High-Pitch Sore Loser]] (+4/+4 permanently to allies per Dragon summoned last combat) with Tier 1 Kickstart summoners [[unit:Basilisk Broodmaster]] and [[unit:Metalhead Emberclaw]]. It works from **Tier 3**, the earliest Gulfang engine, but it uses the same slot as Salty Sore Loser.
15. **Madame's Encore + Bjorn** ([[dealer:mortimer]] + [[dealer:jingle_jack]]). [[unit:Madame Ghoulish]] (Cursed; "Death: Give your Undead +10/+10 everywhere, then summon an exact copy of me without this Death ability"), [[unit:Abusive Necro-Daddy]] adds Revive so it dies twice, and [[unit:Double-Trouble Bjorn]] doubles each Death: +40/+40 to every Undead in one fight.
16. **Starbound Recursion** ([[dealer:elyra]]). Cast the Focus Spell from [[unit:Starbound Zephyr]] **last** ("Give a unit +9/+9. Repeat for each Focus Spell you cast this turn"), then [[unit:Recursive Fizzlewick]] recasts it on itself 3 times at End Turn. It builds one unit with hundreds of permanent stats. It is weak to single-target removal such as [[unit:Deadly Joke]].
17. **Baewatch Beach Bomb** ([[dealer:tuck]]). [[unit:Staycation Leviathan]] ("Kickstart: Open 4 Baewatch Treasures") + [[unit:Sun-Kissed Seraphine]] ("When you open a Treasure in combat give your units +4/+4 permanently"): +16/+16 permanently every combat, +32/+32 with a Golden Staycation. [[unit:Big Kahuna Titan]] opens one more per Pirate attack (5 uses). It uses the other side of the Leviathan and Seraphine forks from #4.
18. **Wrenching Module Factory** ([[dealer:mimi]]). [[unit:Wrenching Outmaneuver]] + Module sources: [[unit:Collab Lass]] (2 a turn), [[unit:Scrapped Madcap]], [[unit:Captain Handy]] (an [[spell:Augment Spell#Spell_Augment]] each turn) and [[unit:Captain Sparks McFly]] (one each combat). About +10/+10 to every Gnome a turn, and it doubles when Golden.
19. **Recall Chain** ([[dealer:roni]]). [[unit:Unifying Swordmaster]] ("Play: Trigger your units' Combo abilities and give your units +3/+3 for each Combo triggered") placed left of [[unit:Recaller Lyrielle]] comes back every turn for a free replay. [[unit:Echo Weaver]]'s 2 Recalls add more replays, and [[unit:Triumphant Archivist]] grows +12/+12 per Combo **this game** at every Kickstart.
20. **Warhorse Stampede** ([[dealer:jingle_jack]]). Sell [[unit:Thrashing Death Metal]] with 3 factions on the board to get 3 [[unit:Warhorse]]s. Each one's Play gives +4/+4 to an ally of each faction and a Neutral. Sell each one back for 1 Coin, which fires [[unit:Soldout Recruit]] (+1/+1 to allies per sale). [[unit:Sovereign Shakka]] adds +4/+4 per faction at End Turn. It works in **every** run, whatever you draw.

## Economy: making maximum profit

### The exchange rate

Official numbers: you start with 3 coins and gain 1 more each turn. A unit costs 3, sells for 1, and a refresh costs 1. Every turn you don't upgrade, the upgrade cost drops by 1, and every upgrade to Tiers 2–5 lets you pick a relic. So:

- **A free unit is worth 3 coins.** A free refresh is worth 1.
- **Replacing a unit costs 2 coins** (buy 3, sell back 1).
- **"Max profit" means converting coins into permanent stats at the best rate**, not hoarding them. Most top engines (Armsbearer, Lunging Leviathan, Thrashing Death Metal) are coin-to-stat converters.

### The best coin engines

| Engine | Dealer | How it pays | When | Watch out |
|---|---|---|---|---|
| [[unit:Grand Heist Grifter]] + [[unit:Strongarm Flexer]] | [[dealer:barmund]] | 2 Brews: a free refresh of Dwarves ("your most common faction"), then "Steal all units from the Shop". That's 3 free units (9 coins) every turn | Tier 3 (turn 4+) | Grand Heist uses the same slot as [[unit:Penny-Pinching Grifter]] (+3 Coins per Cheers). The hand limit is 6 |
| [[unit:Whetstone Armsbearer]] rebuy loop | [[dealer:thunk]] | Sell the old copy and buy the next: +4, +7, +10, +13 … to every Orc for 2 coins net | Tier 2–7 | Owning 3 copies merges them. Keep 2 unless you want the Golden |
| [[unit:Lunging Leviathan]] buy-play-sell | [[dealer:tuck]] | 6 Treasures for 2 coins net, each one a full Plunder chain | Tier 5 | It shares a slot with Staycation Leviathan |
| [[unit:Turncoat Corsair]] | [[dealer:tuck]] | "Sell: Gain 3 Coins next turn": +2 net per cycle | Tier 4 | The coins arrive next turn |
| [[unit:Unity Unleashed]] | [[dealer:jingle_jack]] | "Start Turn: Gain 3 Coins" (Golden 4): an extra unit every turn | Tier 4, every run | It shares a slot with [[unit:Charging Unity]] |
| [[unit:Death Metal Pays]] + [[unit:Double-Trouble Bjorn]] | [[dealer:jingle_jack]] | Each death gives 2 Warhorses that "sell for 4 coins": 8 Coins | Tier 5 | Needs 2 free hand slots |
| [[unit:Progressive Hoarder]] | [[dealer:jingle_jack]] | "Sell: Get (1) extra Coins. Death: Improve my Sell ability by 1 Coin." It grows every fight it dies in | Tier 2 | Slow, best when kept from the early turns |
| [[unit:Zombie Taxman]] | [[dealer:mortimer]] | Cursed, so it dies every fight: "Death: Get a Coin Spell" each combat, twice with Bjorn | Tier 2 | The Coin Spell's exact value isn't in the official data |
| [[unit:Certified Gold Rush]] | [[dealer:thunk]] | "Rage. Attack: Gain 1 Coin next turn." With Multistrike from [[unit:Uruk Captain]] that's 2+ coins per fight | Tier 1 | Must survive to attack twice |
| [[unit:Renowned Glacier Trader]] | [[dealer:gorm]] | "Kickstart: Gain 1 Coin next turn": no condition | Tier 1 | Small, but free every fight |
| [[unit:Devoted Spear Thrower]] + [[relic:Fortune Blade]] + [[relic:Imperial Urn]] | [[dealer:xochi]] | A sacrifice that refunds 1 Coin, +1 Coin from the Blade (first 2 per turn) and +2/+2 to your other units from the Urn | Tier 2 / 5 / 3 | The Urn is in the January 2027 rotation; the Blade is not (it was in December) |
| [[unit:Hatchling Doubler]] / [[unit:Greedy Noxious Drake]] | [[dealer:gulfang]] | 2 Coin Spells per Dragon devoured / a sell for up to 7 Coins after a feast turn | Tier 2 / 5 | Greedy shares a slot with Funkadelic |
| [[unit:Compounding Devilkin]] | [[dealer:brimlet]] | "Discarded: I sell for 1 more Coin (up to 6) and get an exact copy of me" | Tier 1 | It also feeds Mild Gorgon Zola |
| [[unit:Zen Protocol]] | [[dealer:saya]] | "Play and Ambush: Get a Ninja": a free unit per play and per combat entry | Tier 2 | Free units fill the hand |
| [[unit:Illuminated Conjurer]] | [[dealer:elyra]] | "Focus: Get a different Arcanist unit": a free unit (3 coins) every turn | Tier 4 | It shares a slot with Whirling Conjurer |

**Upgrade relics that pay back.** In the January 2027 rotation, [[relic:Moon Dew]] (Roni T3, each unit you play cuts the upgrade cost by 2, 4 uses), [[relic:Warforged Pauldrons]] (Thunk T2, 2 Coin Spells, or 4 if you won the last combat), [[relic:Witch Broom]] (Mortimer T2, a free first unit and a Coin Spell on each upgrade), [[relic:Weekly Wages]] (Saya T3, 2 Coins a turn, 3 uses) and [[relic:Bracer of Midas]] (Barmund T5, +1 maximum Coins, 3 uses) each buy you some tempo.

**Clan War and Gauntlet only: coin spells.** None of these exist in a standard run; the official Spells entry places dealer spells in Clan War and Gauntlet only. The January week-1 pool (1 to 8 January 2027) has [[spell:Jaguar's Aegis]] (Coins that grow by 2 each turn, up to 10; take it early), [[spell:Decayed Source]] (+1 maximum Coins after 10 allies die in combat), [[spell:Captain's Boon#Dealer_Spell_14]] (upgrade cost −2 per empty board slot, so cast it before you fill your board), [[spell:Dealer's Pendant]] (the next unit is free) and [[spell:Tuck's Last Shot]] (saves a heart and pays 3 Coins). When they are offered again, [[spell:First Round Keg]], [[spell:Free Drink]], [[spell:Frost Purse]], [[spell:Unyielding Helmet]] and [[spell:Hodler's Fallacy]] also help your economy.

**Spend it on tier timing.** Upgrade on the turn your next key piece unlocks: Thunk at Tier 2 (Armsbearer) and Tier 3 (Captain); Gorm, Elyra and Mimi at Tier 4; Gulfang, Brimlet and Tuck need Tier 5 for their main payoffs.

## Universal combo pieces

### Neutrals (Jingle Jack is in every run)

The neutral Dealer is in every run, so these pieces combine with whatever 3 factions you draw. Remember that Jack also has one version per slot.

- **[[unit:Double-Trouble Bjorn]]**: "Your Death abilities trigger twice in combat. (5 left!)" It covers faction units too. Best with Mortimer ([[unit:Madame Ghoulish]], [[unit:Zombie Taxman]]), Saya ([[unit:Waylayer Lotus]], [[unit:Straw Hat Outcast]]), Gulfang ([[unit:Funkadelic Noxious Drake]]), Mimi ([[unit:Timely Deliverer]], [[unit:Botsitter Legion]]) and Fiddle (Trap makers).
- **[[unit:Triggered Squire]]**: "Play: Choose a different ally to trigger its Play ability. (1 left!)" A second copy of your best Play: [[unit:Whetstone Armsbearer]], [[unit:Unifying Swordmaster]], [[unit:Shinobro Alliance]], [[unit:Lunging Leviathan]] or [[unit:Gunnar Copperhammer]].
- **[[unit:Castigating Noble]]**: a permanent Golden from Tier 3. It powers [[hero:Frostgild]] and is a cheap way to reach golden breakpoints.
- **[[unit:Sovereign Shakka]]** (End Turn: +4/+4 per faction on the board to different allies) and **[[unit:Honest Fellow]]** (Taunt, Barrier, +2/+2 per faction at Kickstart) reward keeping all 3 factions on the board.
- **[[unit:Vengeful Shakka]]**: "Kickstart: Steal Taunt from all enemy units." It is the neutral answer to Taunt walls (Fiddle Traps, [[unit:Uruk Captain]], [[unit:Nightclaw Posse]]).
- **[[unit:Getova the Mighty]]** ("Kickstart: Allies gain my DMG") is a burst piece. Its slot-mate **[[unit:Getova Here]]** ("Kickstart: Enemy units swap rows") wrecks row-based engines (Uruk Captain's row, [[unit:Zombie Shelob Syphi]]'s row) and drags back-row payoffs into the front.
- **[[unit:Deadly Joke]]**: "Death: Destroy the enemy that killed me." It answers any single giant carry (Starbound, Kunoichi, a lean Gulfang board).
- **[[unit:Unity Unleashed]]** and **[[unit:Soldout Recruit]]**: coins and sell payoffs for any deck that sells.

### Dealer spells (Clan War and Gauntlet only, week 1 of January)

These are **not** part of standard ranked runs (see [which modes use Dealer Spells](/guides/heroes-relics-spells#which-modes-use-dealer-spells)). Use them in Clan War Prep Runs (1 draw every other turn, up to 6) and in Gauntlet. Every combo below still works in a standard run without the spell; the spell is an optional extra.

| Spell | Text | Best combo use |
|---|---|---|
| [[spell:Triggered Demise]] | "Trigger an ally's Death ability." | Cast in the **shop**, so the Death payoff is permanent and the unit still dies later in combat: [[unit:Timely Deliverer]] (+2/+2 per Gnome ally to every Gnome), [[unit:Madame Ghoulish]] (+10/+10 to every Undead) |
| [[spell:Final Save]] | "Give an ally "Death: Give Barrier to all other allies."" | A front-row unit that dies first. It fits Gulfang's Barrier-break Dragons ([[unit:Frostbreath Ru]], [[unit:Superfan Lonewing]]), which pay off each broken Barrier |
| [[spell:Fresh Twig]] | "Return an ally to your hand. Give it +5/+5 for each keyword it has." | Replay a Play payoff: [[unit:Whetstone Armsbearer]], [[unit:Unifying Swordmaster]], [[unit:Shinobro Alliance]], [[unit:Lunging Leviathan]] |
| [[spell:Arcane Carver]] | "Give units in the shop +5/+5 this turn." | Cast it before something absorbs the shop: [[spell:Epic Bracer]] ("Choose an ally to absorb the units in your current Shop") or [[unit:Xolotl Guardian]]'s Ritual |
| [[spell:Beginner's Luck]] | "Make a Tier 1-2 ally Golden." | A strong Tier 2 card: [[unit:Whetstone Armsbearer]], [[unit:Windstrike Grandmaster]], [[unit:Hunting Wolf Gang]] |
| [[spell:Momentum Mallet#Dealer_Spell_13]] | "Give an ally +5/+5 for each unit you've played this game. (Played: 0)" | Cast it late, on a carry that stays on your board |
| [[spell:Puck Stack]] | "Give an ally a random keyword." | A cheap extra on your carry |

Not in this week's pool: [[spell:Oaken Edge]], [[spell:Twinned Tricorn]] and [[spell:Golden Scarab]], the strongest carry spells of late December, and [[spell:Anvil of Fates]]. [[spell:Nightmare Fuel]] ("Your units trigger their Death abilities an extra time in combat") was last offered in June week 1. If it returns, it is the strongest Death multiplier in Clan War and Gauntlet, because it has no use limit.

The January update also added [[spell:Champion's Cup]], [[spell:Hat-Trick]] and [[spell:Horn Blast]], which are in the data but not in the week-1 pool.

## Best faction pairings (3-of-7 draws)

**How the draw works (official).** You equip 7 faction Dealers plus the neutral one. Each run picks **3 of the 7 at random**, and only their units, heroes and relics appear. A specific pair is drawn together in 5 of the 35 possible draws (**1 in 7**). Pairings therefore matter in two ways: they decide which 7 Dealers to equip, and they tell you which plan to pick when a good pair comes up.

**What makes a pairing work:** one Dealer's payoff reads **"your units", "an ally" or "a unit"**, not a race, and the other Dealer makes lots of that event. Race-locked payoffs ("your Undead", "Orc allies", "your Gnomes") do **not** cross over.

| Pair | Rating | The cross-faction combo |
|---|---|---|
| [[dealer:mortimer]] + [[dealer:saya]] | S | [[unit:Pouncing Nightclaw]]: "Kickstart and Avenge(1): … give your units +5/+5 permanently." Mortimer's Cursed units die after every swing, so every swing is an Avenge tick: [[unit:Masquerading Spiders]] alone is 3 deaths = +15/+15 to all. [[unit:Doyenne Ghoulish]] gives every Ninja summon +8/+8 |
| [[dealer:mortimer]] + [[dealer:fiddle]] | S | [[unit:Doyenne Ghoulish]] ("When you summon **a unit** in combat, give it +8/+8") turns 0/1 Tumbler Traps from [[unit:Junkpiled Sapper]] and [[unit:Scheming Scavenger]] into real bodies. [[unit:Riptide Reaver]]'s Avenge counts every Trap death |
| [[dealer:mortimer]] + [[dealer:gulfang]] | S | [[unit:Doyenne Ghoulish]] buffs the Dragons summoned by [[unit:Basilisk Broodmaster]] and [[unit:Metalhead Emberclaw]]. [[relic:Voidbound Blade]] ("Kickstart: Trigger the Death ability of a random ally."; not in the January 2027 rotation) can fire [[unit:Funkadelic Noxious Drake]] while it is still alive |
| [[dealer:mortimer]] + [[dealer:gorm]] | S | [[unit:Soul Blast Seti]] ("Kickstart: Trigger the Death ability of the ally to my left") fires [[unit:Knee Slide Yeti Huckster]]'s "Death: Trigger all Survive abilities of your units" at Kickstart, and Knee Slide still dies later for a second sweep |
| [[dealer:mortimer]] + [[dealer:jingle_jack]] | S | [[unit:Double-Trouble Bjorn]] doubles [[unit:Madame Ghoulish]] and [[unit:Infesting Spider Mama]]. [[hero:Viktor Soul]] ("After an ally's Death ability triggers, give your units +1 DMG permanently. (6 left!)") uses all 6 charges in one fight. It is always available when Mortimer is drawn |
| [[dealer:thunk]] + [[dealer:roni]] | S | [[unit:Windstrike Grandmaster]] ("Kickstart: Give the allies in my row +4/+4 and Multistrike") in the **back** row and [[unit:Uruk Captain]] in front means both rows swing twice. [[unit:Taskmaster Tul'Rag]] counts "each attack your units made" |
| [[dealer:thunk]] + [[dealer:elyra]] | A | [[unit:Costume-Winner Soothsayer]] ("Attack and Slay abilities trigger twice. (3 left!)") doubles [[unit:Spellweaver Beatrix]]'s Attack payout of +6/+6 to your units per Focus Spell cast |
| [[dealer:thunk]] + [[dealer:mortimer]] | A | [[kw:Avenge (X)]] counts any ally death, and Cursed units die after every attack: [[unit:Masquerading Spiders]] feed [[unit:Grimsnout Revenger]] ("Avenge(1): Give your Orcs +4/+2 permanently") |
| [[dealer:gulfang]] + [[dealer:saya]] | A | [[unit:Ravenous Ru]] captures an ally and, on Attack, summons a copy of it: a captured Ninja's copy is a Ninja summoned in combat for [[unit:Shuriken Savant]] |
| [[dealer:gulfang]] + [[dealer:roni]] | A | [[kw:Combo]] fires on any unit of at least its Tier, whatever the faction (community-tested), so Gulfang's Play-devour turns trigger Roni's Combos |
| [[dealer:roni]] + [[dealer:gorm]] | A | [[unit:Windstrike Grandmaster]] gives [[unit:Volley Yeti Huckster]] Multistrike: two Attack triggers, two Survive sweeps |
| [[dealer:roni]] + [[dealer:tuck]] | A | Tuck's Tier 5 plays fire Roni's Combos, and replaying [[unit:Lunging Leviathan]] repeats its 3 Treasures |
| [[dealer:xochi]] + [[dealer:roni]] | A | [[unit:Altar of Divinity]] (Tier 5, "Play: Discover a Guardian") hands you high-Tier plays that fire every Combo |
| [[dealer:xochi]] + [[dealer:saya]] | A | [[unit:Kunoichi Twinblade]] ("Ambush: Gain DMG equal to the total DMG of units in your hand") counts Xochi's big Guardians and Paragons held in hand |
| [[dealer:barmund]] + [[dealer:roni]] | A | [[unit:Grand Heist Grifter]] steals the whole Shop into your hand. Every stolen unit you play counts for [[unit:Archmage Caedrel]] ("+4/+4 for each unit you played this turn") and can fire a Combo |
| [[dealer:barmund]] + [[dealer:xochi]] | A | [[unit:Primordial Exorcist]] pumps the Shop "this game", and [[unit:Grand Heist Grifter]] steals the whole pumped Shop |
| [[dealer:mimi]] + [[dealer:tuck]] | A | [[unit:Sun-Kissed Seraphine]] gives "your units" +4/+4 permanently per Treasure opened in combat, Gnomes included |
| [[dealer:mimi]] + [[dealer:thunk]] | A | Equip either version of Thunk's Tul'Rag slot (one, not both): [[unit:Tyrranical Tul'Rag]] buffs "all allies" in the fight, or [[unit:Taskmaster Tul'Rag]] counts every attack your units made, Gnome tokens included, for a permanent End Turn Orc buff |

**Mortimer is the universal partner.** It has five S pairings, because its best payoffs ([[unit:Doyenne Ghoulish]], [[unit:Riptide Reaver]], [[hero:Viktor Soul]], and [[relic:Voidbound Blade]] when it is in the rotation) don't care about race. With Mortimer and its four S partners (Saya, Fiddle, Gorm, Gulfang) in your 7, Mortimer is drawn in 3 of 7 runs, and in 14 of those 15 draws at least one S partner comes with it. That is **40% of all runs** with an S cross-faction plan, plus the Bjorn line whenever Mortimer appears.

**Loadout cautions for cross-faction plans:**

- [[unit:Doyenne Ghoulish]] uses the same slot as [[unit:Madame Ghoulish]]. Equip Doyenne only if your lineup leans on Mortimer pairings.
- [[unit:Knee Slide Yeti Huckster]] uses the same slot as [[unit:Volley Yeti Huckster]], so the Gorm + Mortimer Seti line costs you Gorm's best solo engine.
- [[unit:Riptide Reaver]] uses the same slot as [[unit:Riptide Bulwark]] (the Zombie ladder bank).
- Heroes come only from the 3 drawn Dealers, so a cross-faction hero ([[hero:Viktor Soul]], [[hero:Frostgild]]) only appears when its Dealer is drawn.

**An example 7 built for pairings** (our suggestion): [[dealer:mortimer]], [[dealer:saya]], [[dealer:fiddle]], [[dealer:gulfang]], [[dealer:gorm]], [[dealer:thunk]], [[dealer:roni]]. It holds every S pairing above, and it includes the four Dealers with the best combined matchup scores below (Fiddle, Thunk, Gorm, Gulfang).

## Matchup overview

Each Dealer's matchup file scores every opponent from −2 to +2, from that Dealer's own point of view. The files were written separately, so "A vs B" and "B vs A" sometimes disagree. We combined both views: **net = A's scores for itself − every opponent's score against A**. Positive means the Dealer tends to come out ahead. "Jingle Jack" as an opponent means a board that leans on neutrals.

| Dealer | Net | Comes out ahead of | Comes out behind |
|---|---|---|---|
| [[dealer:fiddle]] | **+11** | Thunk, Roni, Gorm, Saya, Brimlet, Mimi, Xochi, Mortimer, Elyra | Gulfang, Jingle Jack |
| [[dealer:thunk]] | +7 | Roni, Barmund, Tuck, Brimlet, Mimi, Xochi, Elyra | Gorm, Fiddle, Jingle Jack |
| [[dealer:gorm]] | +7 | Thunk, Roni, Barmund, Tuck, Mimi, Xochi, Mortimer | Fiddle, Elyra |
| [[dealer:gulfang]] | +6 | Saya, Tuck, Mimi, Fiddle, Elyra | Barmund |
| [[dealer:saya]] | +3 | Barmund, Mimi, Xochi, Mortimer, Jingle Jack | Tuck, Gulfang, Fiddle |
| [[dealer:elyra]] | +1 | Gorm, Tuck, Brimlet, Xochi | Thunk, Gulfang, Fiddle |
| [[dealer:barmund]] | +1 | Roni, Gulfang, Mortimer, Jingle Jack | Thunk, Gorm, Saya |
| [[dealer:tuck]] | −2 | Saya, Mimi, Mortimer, Jingle Jack | Thunk, Gorm, Xochi, Gulfang, Elyra |
| [[dealer:brimlet]] | −2 | Mimi, Jingle Jack | Thunk, Roni, Fiddle, Elyra |
| [[dealer:roni]] | −3 | Brimlet, Jingle Jack | Thunk, Barmund, Gorm, Fiddle |
| [[dealer:jingle_jack]] | −4 | Thunk, Mortimer, Fiddle | Roni, Barmund, Saya, Tuck, Brimlet, Mimi |
| [[dealer:mortimer]] | −8 | Mimi, Xochi | Barmund, Gorm, Tuck, Saya, Fiddle, Jingle Jack |
| [[dealer:mimi]] | −8 | Jingle Jack | Thunk, Gorm, Saya, Tuck, Brimlet, Gulfang, Mortimer, Fiddle |
| [[dealer:xochi]] | **−9** | Tuck | Thunk, Gorm, Saya, Mortimer, Fiddle, Elyra |

### Why the top and bottom look like this

- **Fiddle is the most-favored Dealer.** [[kw:Heckle]] reads "Before an enemy attacks X times, do something", so the Dealers that win by attacking more feed it: Thunk's Multistrike, Mortimer's Cursed swarms, Elyra's Multistrike spells. Nine of the 13 other matchup files rate themselves unfavored against Fiddle. Its two bad matchups show the counter-plan. **Gulfang** has [[kw:Flying]] (aims at the back row, where the Heckle units sit), [[kw:Cleave]] (clears 1-HP Traps) and [[unit:Maw]] ("Kickstart: Capture the enemy opposite to me"). A **Jingle Jack** board brings [[unit:Getova Here]], which drags back-row Heckle units forward, and [[unit:Vengeful Shakka]], which steals the Traps' Taunt.
- **Thunk and Gorm** win on tempo and on attacks. Thunk's spike comes at Tier 2–3, before most engines are online. Gorm's Survive engine is paid by the opponent's own swings ([[kw:Survive]]: "either you attack an enemy or an enemy attacks you"), and Frostbite on a tall board wastes its biggest swings.
- **Gulfang** has the most reach: Flying, Cleave, Capture and [[unit:Bountiful Sore Loser]] ("+6/+6 permanently each time a Dragon ally kills an enemy"). It punishes every deck that keeps its payoffs in the back row.
- **Xochi, Mimi and Mortimer are the most countered.** Xochi's stats sit on a few tall units, and it has almost no Cleave, Overwhelm or back-row reach. Mimi's payoffs ([[unit:Wrenching Outmaneuver]], [[unit:Watts the Freak]]) are back-row Ongoing units that must stay alive, and its pool has no Flying, Cleave or Overwhelm. Mortimer's many small Cursed swings feed both Fiddle's Heckles and Gorm's Survives.

The full grid, with the reasoning, threats and positioning for every pairing, is on the [Matchups page](/matchups).

## Reading the lobby

Every team you face is a recorded team from another player's run (official: asynchronous matchmaking). In the Group Stage you play 5 rounds against the 7 other players in your group (Win 3, Draw 1, Loss 0; top 4 advance). Each fight shows you an opponent's board, so use what you see:

- **You see Heckle units and Taunt Traps (Fiddle).** Every extra attack you make is their stats. Get more out of each swing: [[unit:Farshot Volley]] ("Attack: Deal 6 DMG to units in the back row") hits every back-row Heckle unit with one attack, and its slot-mate [[unit:Double-Nocked Farshot]] pings at Kickstart, before any enemy swing. Flying, Cleave and [[unit:Getova Here]] also reach the Heckle units. Recruit-phase engines (Harmonic, Cheers, Plunder) keep growing however the fight goes.
- **You see Flying and Cleave (Gulfang).** Flying must still deal with Taunt first (community-tested), so a back-row Taunt protects its column. Don't line up three payoffs in one row against Cleave.
- **You see Piercing (Elyra).** [[kw:Piercing]] hits the whole column, so don't put your Taunt and your back-row carry in the same column.
- **You see Frostbite (Gorm).** A Frostbitten unit deals no damage "until it Attacks or takes damage", so go wide rather than tall. A Multistrike unit loses only its first swing.
- **You see one giant carry** (Starbound, [[unit:Kunoichi Twinblade]], a lean Gulfang board). [[unit:Deadly Joke]] trades for it, and Capture or Frostbite ignore its size.
- **You see a wide board of small units** (Saya summons, Mortimer Spiders, Mimi Links). Cleave and Overwhelm spill do most damage here. Beware: every Linked death feeds [[unit:Watts the Freak]], and every ally death feeds Avenge payoffs.
- **You see row engines** (Uruk Captain's row, Shelob's row). [[unit:Getova Here]] swaps the enemy rows at Kickstart.
- **Your own engine is slow** (Brimlet, Gulfang, Tuck, Xochi at Tier 5). Group Stage points count, and a draw is still 1 point. Spend the early turns on tempo units and the coin engines above, and switch to the engine on the Tier 5 turn.
- **Final Stage (3 hearts).** Only permanent stats carry over. Combat-only bursts (Tyrranical Tul'Rag, Crimson Tonalli) win the fight they are in. In Clan War and Gauntlet only (not in a standard run), the dealer spells [[spell:Anvil of Fates]] and [[spell:Tuck's Last Shot]] each save one heart.

## Sources

- https://wiki.arcanerush.geargames.com/guide/beginner (official: lineup and 3-of-7 draw, economy numbers, slot order for attacks, Kickstart and End Turn, merging, Triple Reward, hand size, relic pick on upgrade, matchmaking, Group and Final Stage rules)
- https://wiki.arcanerush.geargames.com (official: unit, golden, hero, relic and spell text; keyword definitions; relic and spell rotations)
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Spells (official: "Spells are used in both Clan War and Gauntlet. All players share a pool of 18 spells, which changes each season.")
- https://wiki.arcanerush.geargames.com/guide/clan-war (official: "You can use Dealer Spells during Prep Runs; 1 Spell draw every other turn for up to 6 Spells total.")
- https://arcanerushed.app (community: combat rules marked community-tested, such as column shielding, Taunt and Flying interactions)
- This site's combo and matchup analysis files (`src/data/combos/*.json`, `src/data/matchups/*.json`), checked against the card text above. Rankings, ratings and matchup scores are our analysis.
