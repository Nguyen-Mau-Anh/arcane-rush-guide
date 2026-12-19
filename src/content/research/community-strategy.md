---
title: Community strategy research notes
summary: Raw, sourced notes on community strategy for ARCANE RUSH: Auto Battler (economy, shop, positioning, heroes, relics, dealers, meta). Working notes for writing the guide pages, not a finished page.
order: 900
---

# Community strategy research notes

Working notes, compiled 2026-12-03 (the current season is Season 9, "Jingle Bell Brawl", which started 2026-12-01 ([arcanerushed planner data][ar-home]; [Vyper S9 video][yt-vyper-s9])).
Every bullet links its source. All wording is a paraphrase; lines marked **Analysis** are my own synthesis of the cited sources.
Official wiki facts beat anything here. Where a community claim conflicts with the wiki, the conflict is listed under "Conflicts and open questions".

## 0. How reliable the sources are

- **The overhaul is the main dating line.** In April 2026 (app v2.0.0) the game moved to a card-pack collection model: you equip 7 faction dealers plus Jingle Jack, and each run randomly activates 3 of the 7 ([official Overhaul FAQ][wiki-overhaul]; dated by App Store reviews of v2.0.0 posted 2026-04-12/13 ([App Store reviews RSS][ios-rss])). Vyper's "NEW SEASON UPDATE GUIDE" video went up on 2026-04-13 ([YouTube][yt-vyper-newseason]).
- **Content from before the overhaul is mostly out of date.** That covers the 2023–2025 TapTap posts, the 2025 Steam guide, the Jan 2026 Warlockmomo videos and the arcane-builds.com tier list (Mar 2026). It was built on the old "one dealer + several races" model, and many of the cards it names no longer exist in the current data: Triwraith, Gorathar, Ragecaller, Fungal King, Deadly Pursuit, Ocean Sniper, Maester, Krathrunax, Plaguesis and Cranial Cascade are all absent from the wiki bundle and the planner data ([wiki][wiki-home]; [arcanerushed][ar-home]). Use those sources only for general principles.
- **arcanerushed.app is the richest current source.** It has rules, a "dealer academy" and pages for all 14 dealers. Its builds are credited to the content creator Vyper, and it says hero tiers are voted on each season by the players who own them ([arcanerushed home][ar-home]).
- **arcanerushbook.vercel.app has no strategy content.** It is a collection and loadout tracker (v2.11.22) that lists cards, heroes, relics, packs and relic rotation periods ([arcanerushbook][book]). Vyper links it as the community "collection site" ([Vyper multifaction video][yt-vyper-multi]).
- **The arcanerushed /guide page is not a game guide.** It documents the ArcaneScan companion app: recording, overlay, and the paid tiers that add in-game shop and relic advice ([arcanerushed /guide][ar-guide]).
- **Steam Community could not be opened from this machine.** steamcommunity.com and store.steampowered.com resolve to `::1` locally. The Steam guide and Steam discussion notes below come only from web-search result snippets, so they are lower confidence ([Steam guide 3446953232][steam-guide]; [Steam discussions][steam-disc]).
- **Reddit was unavailable.** The search tool refuses reddit.com and the site returns a bot wall. The official subreddit is r/ArcaneRushBG ([wiki social links][wiki-home]); a v2.4.2 App Store review mentions Reddit threads about a spending boycott ([App Store reviews RSS][ios-rss]).
- **YouTube transcripts were unavailable.** Caption requests came back empty, so YouTube notes use only titles, descriptions and dates. The Take On The Moon descriptions read like generic or AI-written marketing copy: some claims do not match game data (for example "Ninjas: Lethal First Strike"), and they mention a dealer "Vaelor" that appears in neither the wiki nor the planner data. Treat that channel as low confidence ([TOTM tier list Aug 2026][yt-totm-tier-aug]).

## 1. Economy and shop

- Base economy, as the community planner states it: you start on 3 coins and get +1 per turn. A unit costs 3 and sells for 1. A refresh costs 1 and shows 3 new units. You can freeze the shop. Your hand holds 6 cards, and extra cards are destroyed ([arcanerushed rules][ar-home]).
- An older Steam guide snippet adds a 10-coin income cap, a 5-tier shop, and an upgrade cost that drops by 1 each turn. It dates from before the overhaul, so confirm the cap against the wiki ([Steam discussions/guide snippet via search][steam-disc]).
- **Unspent gold disappears at the end of the turn**, so plan every turn's spending (Steam discussion snippet, older) ([Steam discussions][steam-disc]). One hero changes this: Cryptomancer (Mortimer) carries unspent gold over ([arcanerushed /dealers/mortimer][ar-mortimer]).
- A Steam commenter's leftover-coin rule (older): if spending has left you unable to afford the shop upgrade, reroll down to 3 coins, because 3 is the price of a unit ([Steam discussions][steam-disc]).
- Vyper, a Grandmaster player, lists "Economy" as tip 4 of 10. Manage your budget and look for ways to raise income, because more money means more cards ([Vyper 10 tips][yt-vyper-10tips]).
- Vyper's tip 7: when choosing relics, take economy relics whenever possible, although the right pick still depends on the match ([Vyper 10 tips][yt-vyper-10tips]).
- **Analysis: economy relics in the current dealer kits** (relic text as listed on arcanerushed): Thunk's Trophy Necklace (T3: 4 coins after your next buy), Saya's Tiger Claw (T2: 5 coins after 2 turns), Tuck's Headhunter's Medal (T3: +3 coins each time you upgrade), Gulfang's Drakeheart Ruby (T2: +1 maximum coins after 3 turns), Mimi's Heavy Wheel (T2: upgrades get 1 cheaper each turn, 5 uses), Xochi's Fortune Blade (T5: a coin for each of the first 2 sacrifices or sells per turn) and Mortimer's Metal Spikewheel (T2: a Discover after spending 18 coins) ([arcanerushed dealer pages][ar-home]). Relics rotate by season, so check them against the official seasonal rotation data ([official Overhaul FAQ][wiki-overhaul]).
- Take On The Moon's beginner video lists a "10 Gold Rule" and win/loss streaks as chapter topics. The description doesn't explain either one, and streak mechanics are not confirmed in the official data, so treat both as unverified ([TOTM How To Play][yt-totm-howto]).
- A tip from an older TapTap review: if you can't yet afford an upgrade, freeze the shop to keep the units you want and buy them next turn ([TapTap reviews][taptap-reviews]).

## 2. Leveling and shop tiers

- The upgrade cost drops by 1 for every turn you don't upgrade. Upgrading shows units of the new tier and every tier below it ([arcanerushed rules][ar-home]).
- A Steam commenter frames upgrading as a trade: it risks your current board for access to stronger units, while staying put keeps the board strong but risks falling behind (older snippet) ([Steam discussions][steam-disc]).
- Vyper's tip 1 is greed versus tempo: if your trophy position is completely safe, play greedy ([Vyper 10 tips][yt-vyper-10tips]).
  - **Analysis:** read "greedy" here as upgrading early or skipping a board buy. That fits the Group Stage, where losses cost points rather than hearts.
- Several top heroes on arcanerushed are tier-climbing tools:
  - Aemon Mysticheart (Roni): upgrades cost 1 less, and the shop upgrades by itself when the cost is below your unit count.
  - Baron Thraal (Brimlet): after 3 units played, the next upgrade costs 3 less.
  - Gemlord Ondars (Mimi): you start at shop tier 2.
  - Sylveig Thornbriar (Barmund): 3 free tier-locked refreshes after each upgrade.

  These are the planner's own ratings ([arcanerushed /dealers/roni][ar-roni]; [/dealers/brimlet][ar-brimlet]; [/dealers/mimi][ar-mimi]; [/dealers/barmund][ar-barmund]).
- Apex The Entertainer (2026-04-16, right after the overhaul) claims a Dwarf ranked line that never upgrades past shop tier 2 and still gets huge stats. He says it may get patched, so it is a dated exploit-style claim ([YouTube Apex][yt-apex-dwarf]).
- Upgrading is also when you get relics: each new shop tier offers a relic of that tier from your equipped set ([arcanerushed rules][ar-home]; [Steam guide snippet][steam-guide]).

## 3. Rerolling, freezing and shop manipulation

- Vyper's tip 5, shop manipulation: the pool holds 6 copies of each card. Every copy you hold on board or in hand is one fewer the shop can offer ([Vyper 10 tips][yt-vyper-10tips]; [arcanerushed rules][ar-home]).
  - **Analysis:** read literally, holding copies makes that card less likely to appear. What actually rises are your odds of seeing the *other* cards you want, because the pool you roll from gets smaller. Hoarding copies also blocks opponents from those copies only within your own run's pool. Confirm with the community whether the pool is per player or shared, since the async matchmaking suggests it is per player.
- The arcanerushed Roni "Shop Buff" line: buff units while they sit in the shop (a temporary buff), freeze them, and the buff stays with them when you buy ([arcanerushed /dealers/roni][ar-roni]).
- Refresh-discount heroes the planner ranks highly:
  - Mistress Erzsebet (Brimlet): first refresh each turn is free and tier-locked. The planner says Vyper calls her fantastic overall.
  - Captain Brownbeard (Tuck): 2 free refreshes after each upgrade.
  - Commander Lucius (Roni): after 5 refreshes, units in the current shop cost 2 less.

  ([arcanerushed /dealers/brimlet][ar-brimlet]; [/dealers/tuck][ar-tuck]; [/dealers/roni][ar-roni])
- Vyper's tip 8: learn when to pivot to another faction if the cards for your planned build aren't showing up ([Vyper 10 tips][yt-vyper-10tips]).
- An App Store reviewer (v2.7.1, 2026-11-03) complains that shop odds for any one card are tiny, with 3 active factions plus neutrals. They quote a figure of about 1.85% per slot at tier 5, which is unverified ([App Store reviews RSS][ios-rss]).
  - **Analysis:** this is the case for flexible builds and the always-available neutral pool, rather than forcing one exact card.

## 4. Golden units and tripling

- Three copies merge automatically into a Golden. The Golden takes the stats of the 2 strongest copies and gets a stronger ability. Playing a Golden gives a Discover at shop tier +1 ([arcanerushed rules][ar-home]; the official beginner guide says the same ([wiki beginner][wiki-beginner])).
- Heroes that improve Golden units, as the planner rates them:
  - Brelin Overdrive (Mimi, A): +5/+5 on each Golden you play.
  - Rorik Goldvein (Fiddle, A): Goldens need only 2 copies, but you lose the Golden reward and upgrades cost 1 more.
  - Arcane Alchemist (Fiddle, B): playing a Golden refills your coins once per turn.
  - Lieutenant Sam (Tuck, A): Discover a Golden once per game.
  - Frostgild (Tuck, S): +6/+6 to allies at End Turn while a Golden is on board.
  - Dryar Orion (Roni, B): a Golden Discover after 5 turns, twice per game.

  ([arcanerushed dealer pages][ar-home])
- Fiddle: the planner notes, via Vyper, that a golden Prize-Winning Shroomer is the Goblin card to make golden first. It is also the key piece for the Naughty Spanker relic line ([arcanerushed /dealers/fiddle][ar-fiddle]).
- Gunhild The Seer (Brimlet, A): the first time you sell a given unit you get a plain copy back (once per turn), and that copy counts toward a triple ([arcanerushed /dealers/brimlet][ar-brimlet]).
- Take On The Moon calls Golden units the key to winning the late game. That is the creator's framing, given without detail ([TOTM How To Play][yt-totm-howto]).

## 5. Positioning

The general rules below are what arcanerushed records as confirmed rules ([arcanerushed rules + positioning data][ar-home]):

- **Layout and attack order.** The board is two rows of three: slots 1–3 in front, 4–6 behind. Attacks go from slot 1 to slot 6, and the two sides alternate one attack each. The same order drives Kickstart and End Turn triggers.
- **First attacker.** The side with more units on board attacks first; a tie is a coin flip.
  - **Analysis:** a full 6-unit board gives you the first swing, which is why many dealer pages say to go wide.
- **Shielding is by column.** Slot 1 shields 4, slot 2 shields 5, and slot 3 shields 6. Losing slot 2 exposes slot 5 even while slots 1 and 3 are still alive.
- **Targeting.** An attacker picks uniformly at random among its legal targets. A unit summoned into a dead unit's slot takes over that slot's place in the attack order.
- **How the targeting keywords interact:**
  - Taunt ignores shielding, so a Taunt unit in the back row is as easy to target as one in front.
  - Flying aims at the back row, but still has to hit Taunt first.
  - Ranged alone doesn't reach the back row; it only avoids return damage.
  - Stealth stops direct attacks but not splash, spill or ability damage.
  - Cleave hits the target's row neighbours only, at full damage.
  - Overwhelm spills excess damage once, to one random enemy.
  - First Strike avoids return damage only when the attack kills.
  - Barrier is used up by the first damage of any kind.
  - Rage keeps HP at 1 or more only during the unit's own attack.

Other notes:

- The older Steam guide also tells you to place units in the order you want them to attack (front to back, left to right) ([Steam guide snippet][steam-guide]).
- Vyper's tip 3 is positioning, which he calls very, very important ([Vyper 10 tips][yt-vyper-10tips]).
- A Gulfang Death-summon caveat: a summon needs an empty slot, and a dying unit frees only its own slot. Leave 1–2 slots open when a Drake summons more than one body ([arcanerushed /dealers/gulfang][ar-gulfang]). An older Warlockmomo video made the same point about keeping a slot free for multi-summons ([YouTube Warlockmomo dragons][yt-wm-dragons]).
- Demons (older advice): keep a slot open so you can cycle Demons with Play abilities ([YouTube Warlockmomo demons][yt-wm-demons]).

Per-dealer slot advice is in section 12.

## 6. Hero usage

- Vyper's tip 2: check which heroes your opponents are using in the match ([Vyper 10 tips][yt-vyper-10tips]).
- Every hero belongs to one dealer, and exactly 5 must be equipped per dealer. A run can only offer heroes from its 3 active dealers ([official Overhaul FAQ][wiki-overhaul]).
  - **Analysis:** equip 5 heroes on every dealer you run, because any 3 dealers can come up.
- How many heroes you choose from: older community notes say you pick 1 of 2 random heroes, or 1 of 3 with the battle pass. This predates the overhaul, so confirm it in game ([web search summary of the Steam guide/reviews][steam-guide]).
- arcanerushed lists a top-5 for each dealer and leaves out all Common heroes, which it calls not viable ([arcanerushed dealer pages][ar-home]).
  - **Analysis:** the heroes it ranks highly fall into four groups:
    - Economy and tempo: refresh or upgrade discounts, cheaper first buy.
    - Board-wide permanent buffs: Grimgut Skullcleaver, Viktor Soul, Orwin.
    - Last-unit-standing insurance: Old Zirguk, Tobias the Blessed, The Golden Sentinel.
    - Kickstart burst: Rin Shadowstrike, Mad Monk Morgaz, Barbarian Jordani.
- The Golden Sentinel (Xochi, S): the planner reports that Vyper rates it the best or second-best hero in the game, and the best for tempo ([arcanerushed /dealers/xochi][ar-xochi]).
- Elder Tezozomoc (Xochi, A): the planner reports that Vyper calls it the safest choice ([arcanerushed /dealers/xochi][ar-xochi]).
- Varnak Ashbeard (Gulfang, B): the planner reports that Vyper calls it pretty busted, especially in late-game builds ([arcanerushed /dealers/gulfang][ar-gulfang]).
- Leroy Soulfyre (Mortimer, B): the planner reports that Vyper calls it good for tempo but warns that Taunt is not always available ([arcanerushed /dealers/mortimer][ar-mortimer]).
- An older Steam guide snippet names heroes for specific builds: Cheery Garonne for Taunt or low-damage front lines, and Gorm Knut for bounce-to-hand. Neither hero is in the current data ([Steam guide snippet][steam-guide]).
- Player complaints: some hero powers are much stronger than others ([Steam discussions snippet][steam-disc]). Before the overhaul, starter heroes felt close to useless at higher ranks ([App Store reviews RSS][ios-rss]).

## 7. Relic choices

- Relics unlock at Silver IV with Fiddle. You equip relics of tiers 2–5 per faction and pick one each time you reach a new shop tier ([arcanerushed rules][ar-home]). The official beginner guide says the same ([wiki beginner][wiki-beginner]).
- Relics are no longer bought or upgraded. They rotate each season, possibly with mid-season changes ([official Overhaul FAQ][wiki-overhaul]).
- Vyper: take economy relics whenever you can (tip 7). He also posted a Season 9 relic guide on 2026-11-30; its content is not in the description ([Vyper 10 tips][yt-vyper-10tips]; [Vyper S9 relic guide][yt-vyper-s9]).
- arcanerushed links relics to its play styles ([arcanerushed dealer pages][ar-home]):

  | Dealer | Relic | Play style |
  |---|---|---|
  | Roni | Emerald Charm | Shop Buff |
  | Roni | Verdant Hand | Combo |
  | Barmund | Goldstem, Mithril Mead | Brew lines |
  | Gorm | Hearthkeeper's Mark, Viking Crest | all three lines |
  | Saya | Fury Strike Gloves | Board Buff |
  | Tuck | Treasure Map, Prohibited Rum | Treasure/Bounty |
  | Mimi | Polar Express | Link |
  | Mimi | Snowcap Pine | Modules |
  | Xochi | Marching Beat, Imperial Urn, Ancient Crest, Fortune Blade | Ritual/Sacrifice |
  | Gulfang | Emberclaws | Devour |
  | Mortimer | Voidbound Blade, Midnight Snack, Revival Scroll | all lines |
  | Fiddle | Naughty Spanker, Makeshift Spork | all lines |

- Fiddle's Naughty Spanker (T5) setup: put a golden Prize-Winning Shroomer in the front-left slot. Kickstart destroys it, its Death effect fires, and it comes back ([arcanerushed /dealers/fiddle][ar-fiddle]).
- An older review says the relic system was the game's best feature, though it came before the overhaul ([App Store reviews RSS][ios-rss]).

## 8. Choosing dealers and building the loadout

- You equip 7 faction dealers plus Jingle Jack. Each faction dealer has a fixed loadout of 20 units, each with 5 or more card versions to choose from. "Card Quick Equip" puts your rarest owned version in each slot. The "Main Dealer" choice is cosmetic only ([official Overhaul FAQ][wiki-overhaul]).
- **Analysis:** because 3 of the 7 are drawn at random, every equipped dealer needs to be playable. One weak dealer shows up in about 43% of runs (3/7), so even out your investment instead of maxing one dealer. Several App Store reviewers complain that being made to fill 8 dealer slots spreads F2P resources thin ([App Store reviews RSS][ios-rss]).
- Each arcanerushed dealer page offers a planner that builds the best loadout from the cards you own, plus 2–5 named "play styles" with key cards, heroes and relics ([arcanerushed dealer pages][ar-home]).
- Vyper (2026-10-03) made a "multifaction" guide covering his favourite multi-faction cards and the tech cards that support mixed boards ([Vyper multifaction][yt-vyper-multi]). Take On The Moon tells beginners to avoid mixing races ([TOTM How To Play][yt-totm-howto]).
  - **Analysis:** neutral and multi-faction payoffs such as Sovereign Shakka and Thrashing Death Metal reward mixing, so the "don't mix" advice is a beginner simplification.
- The Steve on TapTap (2026-05-24, after the overhaul): each faction has several viable lines, for example sacrifice or ritual for Aztecs and curse or revive for Undead. Treat the dealer the way you would a Battlegrounds hero. With the right setup, a Common card can perform like a Legendary ([TapTap reviews][taptap-reviews]).
- Clan Wars use a 9-dealer lineup plus 1 neutral. Each of the 3 prep runs draws 3 dealers, and a dealer can't be reused within that war, so you need depth across 9 dealers ([official Overhaul FAQ][wiki-overhaul]).

## 9. Jingle Jack and the 3-of-7 mechanic

- Jingle Jack is the only neutral dealer and can't be removed from the lineup. Every run includes his cards. He has no heroes or relics ([official Overhaul FAQ][wiki-overhaul]; [arcanerushed /dealers/jinglejack][ar-jj]).
- arcanerushed: because every run has 3 or more factions active, his payoffs that count factions are reliably strong. The plan is a wide, mixed board with chained Death effects and keywords spread across the board ([arcanerushed /dealers/jinglejack][ar-jj]). Key cards:
  - Sovereign Shakka: +4/+4 to different allies at End Turn for each different faction on board.
  - Double-Trouble Bjorn: makes Death triggers fire twice.
  - Shay Everlight: gives allies keywords when it dies.
  - Thrashing Death Metal: when sold, gives a Warhorse for each faction on board.
- Jingle Jack positioning ([arcanerushed /dealers/jinglejack][ar-jj]):
  - Keep Bjorn alive in the back.
  - Put Shay toward the front so it dies early.
  - Protect Shakka in the back so its End Turn buff keeps applying.
- Vyper's tip 6: neutral is the best faction because you see it every game. Spend standard tokens on Jack's pack until you can't buy any more from it ([Vyper 10 tips][yt-vyper-10tips]).
- Gulfang Death-summon chains pair with Double-Trouble Bjorn ([arcanerushed /dealers/gulfang][ar-gulfang]).
- **Caution:** Vyper's 2026-10-16 balance video says a Bjorn card was nerfed but doesn't say which one. Re-check the current text of Double-Trouble Bjorn before repeating arcanerushed's advice ([Vyper balance update][yt-vyper-balance]).
- Take On The Moon (Aug 2026) put Jingle Jack in "unplayable". That clashes with Vyper's view and with the fact that you can't remove him; the channel seems to be judging a Jack-led build, not his neutral cards ([TOTM tier list Aug 2026][yt-totm-tier-aug]). A Play Store developer reply refers to a "season with Jingle Jack" ([Google Play listing][play]).

## 10. Group Stage vs Final Stage

- Group Stage: an 8-player lobby over 5 rounds. A win is worth 3 points, a draw 1 and a loss 0. The top 4 advance ([arcanerushed rules][ar-home]; [Steam guide snippet][steam-guide]).
- Final Stage: everyone starts with 3 hearts and loses one per loss; wins and draws cost nothing ([arcanerushed rules][ar-home]).
- **Analysis:** two consequences follow.
  - A draw is worth 1 of 3 points in the Group Stage, but in the Final Stage it is as good as a win for survival. Defensive, stall-to-draw boards are much better in the Final Stage.
  - Greed is cheapest early in the Group Stage, when you can afford a loss. Vyper's "play greedy when your trophy position is safe" fits this ([Vyper 10 tips][yt-vyper-10tips]).
- A Gorm relic is built around losing hearts: Yak's Saddle (T5) gives an exact copy of one of your units when you lose a heart ([arcanerushed /dealers/gorm][ar-gorm]).
- Matchmaking is asynchronous: you face real players' saved teams from finished runs, and every saved team is cleared within 30 minutes of a balance patch ([arcanerushed rules][ar-home]). Older Steam threads add that bots fill in when few players are online, or depending on rank ([Steam discussions snippet][steam-disc]).
- Gauntlet and Clan Wars use saved teams. The official Gauntlet and Clan War guides belong in the official-content notes, not here ([wiki guide index][wiki-home]).

## 11. Common mistakes

- **Filling the hand with spells you can't use.** A Play Store reviewer got stuck: with a hand full of unplayable spells they couldn't get new cards even with board space free, and had to forfeit. Keep a free hand slot ([Google Play listing][play]). The rules say overflow cards are destroyed ([arcanerushed rules][ar-home]).
- **Putting Rage on a Death payoff that needs to die first.** arcanerushed says Trophy-Toasting Grimsnout should die early to spread its buff, so give it Taunt or Multistrike, never Rage ([arcanerushed /dealers/thunk][ar-thunk]).
- **Summoning into a full board.** Summons with no free slot fizzle ([arcanerushed /dealers/gulfang][ar-gulfang]).
- **Kabus pulling the wrong Ninja.** The Kabus summon your highest-damage Ninja from hand, so make sure your carry is the strongest one there ([arcanerushed /dealers/saya][ar-saya]).
- **Ignoring Combo order.** Elf Combos trigger on the order you play cards in the shop phase, not on board position. Play low-tier Combo Elves first, then higher-tier cards ([arcanerushed /dealers/roni][ar-roni]).
- **Building Aztecs without the core pair.** arcanerushed says Aztecs do little without both a shop buffer (Primordial Exorcist, Flexing Cuicapicqui) and a converter (Xolotl Guardian's Ritual) ([arcanerushed /dealers/xochi][ar-xochi]).
- **Selling the wrong unit.** Warlockmomo lists his own errors in an Undead run: selling a key piece and giving Taunt to the wrong unit. Those cards are from before the overhaul, but the lesson holds ([YouTube Warlockmomo undead combo][yt-wm-undead-joke]).
- **Not drafting "scam" units.** Vyper's tip 9: units like Deadly Joke (Death: destroy the enemy that killed it) or Bloodiest Mary (gives the attacker Cursed before it is attacked) are good answers to huge-stat boards ([Vyper 10 tips][yt-vyper-10tips]; card text from [arcanerushed /dealers/jinglejack][ar-jj] and [/dealers/mortimer][ar-mortimer]).
- **Mixing up permanent and temporary stats.** Stats gained during the recruit phase are permanent; combat gains reset unless the card says "permanently" ([arcanerushed rules][ar-home]; [Steam guide snippet][steam-guide]).

## 12. Free-to-play and progression

- Pity: Premium and Standard packs guarantee a Legendary within 15 packs. The counter resets when a Legendary drops and carries over between pack events. Duplicates turn into Shards for that pack type's Shard Shop ([official Overhaul FAQ][wiki-overhaul]).
  - A Play Store reviewer twice got a duplicate as their pity Legendary ([Google Play listing][play]).
  - A French App Store review (v2.6.3, 2026-10-15) claims pack costs rose from 750 to 1000 coins and that a Legendary now takes 40 packs instead of 20. This is unverified and conflicts with the 15-pack pity in the FAQ ([App Store reviews RSS][ios-rss]).
- The "UNOWNED" tag on a reward means it can't be a duplicate ([official Overhaul FAQ][wiki-overhaul]).
  - **Analysis:** where you get to choose, prefer UNOWNED reward tracks and shard-shop items.
- New dealers unlock through ranked division thresholds, a set number of packs opened, or event packs containing that dealer's cards ([official Overhaul FAQ][wiki-overhaul]).
- Vyper's F2P-related tips ([Vyper 10 tips][yt-vyper-10tips]):
  - Spend standard tokens on Jack's pack first (tip 6).
  - Do every Dealer Dungeon (tip 10).
  - If you spend money, buy through the Club Shop for free bonus rewards (tip 11).

  Dealer Dungeons and the Club Shop are not in the wiki bundle, so confirm in game what they are.
- Reported F2P results, mostly from App Store reviews ([App Store reviews RSS][ios-rss]):
  - A German reviewer reached Master V without spending (v2.4.0, 2026-07).
  - An Australian reviewer calls themselves one of the few F2P players at the top. They later said the paying/F2P gap has become severe (edit around 2026-10).
  - Several reviewers report hitting a wall around Gold, Master or Grandmaster, where opponents have Legendary sets.
  - A Play Store reviewer puts the F2P wall at about account level 250 ([Google Play listing][play]).
- Before the overhaul, the main F2P advice was to guard gold as the scarce resource. Those currencies changed with the overhaul ([App Store reviews RSS][ios-rss]).
- Seasons are monthly. Above Masters, trophies soft-reset to Masters 10; collections carry over ([official Overhaul FAQ][wiki-overhaul]).
- Clan donations were removed with the overhaul ([official Overhaul FAQ][wiki-overhaul]).
- Community tools: ArcaneScan, from arcanerushed, records games and logs your league automatically. Its in-game shop and relic advice needs the "Bought a Round"/"A.L.E." tier ([arcanerushed /guide][ar-guide]). arcanerushbook tracks your collection by pack ([arcanerushbook][book]).

## 13. Per-dealer meta notes

The planner's hero grade (S/A/B) comes from the arcanerushed top-5 list. The "S-grade cards" lines use the planner's internal card grades (S/A/B/C/D), which the site doesn't present as a tier list. Positioning and plans are paraphrased from each arcanerushed dealer page.

### Thunk (Orc)
- **Engine:** attack triggers snowball. Give out Rage and Multistrike early (Uruk Captain). Tyrranical Tul'Rag buffs the board on every Orc attack, Chillin' Orclops stacks, and self-scaling attackers such as Raging Axer close the game ([arcanerushed /dealers/thunk][ar-thunk]).
- **Positioning:** fill all 6 slots. Put "on any Orc attack" engines in slots 1–2, Avenge attackers such as Twinfang Alpha late, and Rage or Taunt bodies in front ([arcanerushed /dealers/thunk][ar-thunk]).
- **Lines:** Rage (Kaz attacking repeatedly) and Summon ([arcanerushed /dealers/thunk][ar-thunk]).
- **Top heroes:** Grimgut Skullcleaver (S), then Mad Monk Morgaz, Khurn Poison-Blade, Old Zirguk and Generalissimo Vrax (all B) ([arcanerushed /dealers/thunk][ar-thunk]).
- **S-grade cards:** The Definitive Kaz, Tyrranical Tul'Rag, Implacable Warchief, Redfang Rager, Frolicking Double Trouble, Uruk Captain, Whetstone Armsbearer ([arcanerushed planner data][ar-home]).
- **Creator opinions:** Take On The Moon (Aug 2026) rated Thunk "Playable" ([TOTM tier list Aug 2026][yt-totm-tier-aug]). Maverick HSBG's Season 5 video features an Orc comp that hits for 6000+ damage (pre-overhaul) ([YouTube Maverick][yt-mav-orc]).

### Roni (Elf)
- **Engine:** Combo order. Play low-tier Combo Elves first, then higher-tier cards to set them off. Faelan Twinspell and the Archivists scale permanently ([arcanerushed /dealers/roni][ar-roni]).
- **Positioning:** Ranged carries in the back, Barrier or Taunt Elves in front, End Turn buffers early in the slot order ([arcanerushed /dealers/roni][ar-roni]).
- **Lines:** Shop Buff (buff, freeze, then buy) and Combo ([arcanerushed /dealers/roni][ar-roni]).
- **Top heroes:** Aemon Mysticheart (A), then Commander Lucius, Lord Astral de Eion, Dryar Orion and Zelia Shadowmancer (all B) ([arcanerushed /dealers/roni][ar-roni]).
- **S-grade cards:** Faelan Twinspell, Triumphant Archivist, Recurring Archivist, Unifying Swordmaster, Sharpshooter Aeris, Glorious Enchanter, Windstrike Grandmaster ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Take On The Moon (Aug 2026) put Roni in "unplayable", calling it too slow ([TOTM tier list Aug 2026][yt-totm-tier-aug]).
  - Take On The Moon also made a "make Elves playable" video with a Goblin hybrid ([YouTube TOTM][yt-totm-search]).
  - Toto's Elf guide is labelled as covering the patch before 2026-09-01 ([YouTube Toto Elf][yt-toto-elf]).
  - Vyper has a "Jack's Elves" Grandmaster guide (2026-03-07, before the overhaul) ([YouTube Vyper][yt-vyper-elves]).

### Jingle Jack (Neutral)
- See section 9 ([arcanerushed /dealers/jinglejack][ar-jj]).
- **S-grade cards:** Double-Trouble Bjorn, Sovereign Shakka, Shay Everlight, Thrashing Death Metal ([arcanerushed planner data][ar-home]).

### Barmund (Dwarf)
- **Engine:** Brews and Cheers. Brew-Mammy Boima passes a Brew to the ally on her left for each Cheers. Cheerer's Union and Dromlim Smash pay off every Cheers. The hand-Brew line uses Toastmaster Thorim (plays Brews from hand twice) and Union Benefactor ([arcanerushed /dealers/barmund][ar-barmund]).
- **Positioning:** End Turn effects resolve in slot order. Put one Dromlim Smash left of Boima and a second Smash later. Vaultkeeper Taunt tanks go in front, and go wide ([arcanerushed /dealers/barmund][ar-barmund]).
- **Lines:** Direct Brews, Hand Brews, Combat Brews ([arcanerushed /dealers/barmund][ar-barmund]).
- **Top heroes:** Yuri Doomhammer (S), Sylveig Thornbriar (A), then Princess Dahl, Tobias the Blessed and Wartime Recruiter (all B) ([arcanerushed /dealers/barmund][ar-barmund]).
- **S-grade cards:** Toastmaster Thorim, Best Brews Lee, Tapmaster Brews Lee ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Take On The Moon (Aug 2026): "50/50" ([TOTM tier list Aug 2026][yt-totm-tier-aug]).
  - App Store complaints describe Dwarves as dominant, both before the overhaul and around the Baewatch event (2026-10) ([App Store reviews RSS][ios-rss]).
  - Apex's Dwarf strategy that stays at tier 2 is from 2026-04 ([YouTube Apex][yt-apex-dwarf]).

### Gorm (Nord / Yeti)
- **Engine:** Frostbite stops an enemy dealing damage until it attacks or is hit. Glacial Gains: Warcry pays out for each Frostbite on each attack, and Avenge Yetis grow from allied deaths ([arcanerushed /dealers/gorm][ar-gorm]).
- **Positioning:** Frostbite sources in slots 1–2, Yeti Taunt tanks (Chonker) in front, Avenge Yetis late ([arcanerushed /dealers/gorm][ar-gorm]).
- **Lines:** Freeze, Yeti, Survive ([arcanerushed /dealers/gorm][ar-gorm]).
- **Top heroes:** Bjorn Icebreaker and Orwin (A), then The Crowfather, Hjalmar Snowstride and Varkoth Chillbloom (all B) ([arcanerushed /dealers/gorm][ar-gorm]).
- **S-grade cards:** Glacial Gains: Warcry, Rhino Ravager, Riderless Rhino, Hunting Wolf Gang, Cold as Ice Queen, Volley Yeti Huckster ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Take On The Moon (Aug 2026): "Playable" ([TOTM tier list Aug 2026][yt-totm-tier-aug]).
  - Maverick HSBG (Season 5, pre-overhaul) highlighted Nords for strong shop buffs ([YouTube Maverick Nord][yt-mav-nord]).

### Saya (Ninja)
- **Engine:** Ambush units arrive mid-combat and scale with your hand. Keep a full hand of high-stat units. Kunoichi Twinblade gains the damage of your whole hand, and Revive lets it go again ([arcanerushed /dealers/saya][ar-saya]).
- **Positioning:** a Stealth carry in a back slot, one durable unit in front, and your carry as the strongest Ninja in hand for the Kabus ([arcanerushed /dealers/saya][ar-saya]).
- **Lines:** Ambush, Hand Buff, Board Buff, Raijin ([arcanerushed /dealers/saya][ar-saya]).
- **Top heroes:** Rin Shadowstrike, Lady Snowshade, Yaguchi Oota and Akali Kitsune (all A), then Ronin Akiko (B) ([arcanerushed /dealers/saya][ar-saya]).
- **S-grade cards:** Nightclaw Posse, Pouncing Nightclaw, Kunoichi Twinblade, Shinobro Alliance, Iron-Grip Ambushido ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Take On The Moon (Aug 2026) put Ninjas in "META" ([TOTM tier list Aug 2026][yt-totm-tier-aug]).
  - An App Store reviewer (2026-09) says new Ninjas were nerfed a few days after release ([App Store reviews RSS][ios-rss]).
  - Vyper has a Ninja faction guide (2026-05-21) ([YouTube Vyper Ninjas][yt-vyper-ninja]).

### Tuck (Pirate)
- **Engine:** Treasures and Bounty feed Plunder. Admiral Booty Bill makes every Plunder a permanent board-wide buff ([arcanerushed /dealers/tuck][ar-tuck]).
- **Positioning:** go wide. Taunt in front, Ranged Pirates such as Zahara Soakshot in back, and the Plunder engine kept alive at the back. If Bodacious Booty is carrying Treasure Death effects, give him Taunt so he dies and sets them off ([arcanerushed /dealers/tuck][ar-tuck]).
- **Lines:** Open Treasures, Bounties ([arcanerushed /dealers/tuck][ar-tuck]).
- **Top heroes:** Frostgild (S), then Lieutenant Sam, Captain Brownbeard, Gideon and Doctor Endus (all A) ([arcanerushed /dealers/tuck][ar-tuck]).
- **S-grade cards:** Admiral Booty Bill ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Take On The Moon (Aug 2026): "50/50", strong on gold but short of late carries ([TOTM tier list Aug 2026][yt-totm-tier-aug]).
  - Vyper has a Baewatch Pirates guide (2026-05-24) ([YouTube Vyper Pirates][yt-vyper-pirates]).
  - Older advice (Warlockmomo): Bounty Hunter cards are good against summon-heavy Undead and Gnomes, because more enemy bodies mean more bounty targets ([YouTube Warlockmomo pirates][yt-wm-pirates]).

### Brimlet (Demon)
- **Engine:** discarding pumps Demons in hand and on board, and Balrock the Fallen fetches tier 4–5 Demons ([arcanerushed /dealers/brimlet][ar-brimlet]).
- **Positioning:** go wide with a tanky Demon in front and Balrock protected ([arcanerushed /dealers/brimlet][ar-brimlet]).
- **Lines:** Combat Discard, Shop Discard, Hand Buff ([arcanerushed /dealers/brimlet][ar-brimlet]).
- **Top heroes:** Gunhild The Seer, Baron Thraal and Mistress Erzsebet (all A), then Felicia Evergreen and Dreadlord Azrath (B) ([arcanerushed /dealers/brimlet][ar-brimlet]).
- **S-grade cards:** Balrock the Fallen, Mild Gorgon Zola, Ankle-Breaker Bullish, Fangirl Gorgon Zola ([arcanerushed planner data][ar-home]).
- **Creator opinions:** Take On The Moon (Aug 2026): "Playable" ([TOTM tier list Aug 2026][yt-totm-tier-aug]).

### Mimi (Gnome)
- **Engine:** Link spreads damage and stat gains across all Linked Gnomes. Augment attaches Modules. Botsitter Gamba buffs Gnomes and summons Linked bodies when it dies ([arcanerushed /dealers/mimi][ar-mimi]).
- **Positioning:** a durable Linked Gnome in front, and Gamba kept alive. Module sharers (Replica Funicycle, Do-U-Even-Lift Bro) only reach their own row, so put them and the units receiving Modules (Johnny Octane, Wrenching Outmaneuver) in one row ([arcanerushed /dealers/mimi][ar-mimi]).
- **Lines:** Link, Modules ([arcanerushed /dealers/mimi][ar-mimi]).
- **Top heroes:** Brelin Overdrive, Gemlord Ondars and Victory Bot (all A), then Mystic Eztli and Count Viggo (B) ([arcanerushed /dealers/mimi][ar-mimi]).
- **S-grade cards:** Bro Over 9000 ([arcanerushed planner data][ar-home]).
- **Creator opinions:** Take On The Moon (Aug 2026): "50/50" ([TOTM tier list Aug 2026][yt-totm-tier-aug]). Warlockmomo (Jan 2026, pre-overhaul) ranked Dwarves and Gnomes as his top pick ([YouTube Warlockmomo dwarves][yt-wm-dwarves]).

### Xochi (Aztec)
- **Engine:** Rituals count down and pay out, Guardians are the finishers, and Altar of Quetzal discovers a Guardian on each reset. The core is a shop buffer plus Xolotl Guardian's Ritual absorbing the buffed shop units ([arcanerushed /dealers/xochi][ar-xochi]).
- **Positioning:** Guardians in front, Ritual accelerators early in the slot order, and go wide ([arcanerushed /dealers/xochi][ar-xochi]).
- **Lines:** Rituals, Sacrifice ([arcanerushed /dealers/xochi][ar-xochi]).
- **Top heroes:** The Golden Sentinel (S), Elder Tezozomoc and Nara Heartwhisper (A), then Nahuani and Paladin Galathil (B) ([arcanerushed /dealers/xochi][ar-xochi]).
- **S-grade cards:** Altar of Quetzal, Crimson Tonalli ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Take On The Moon (Aug 2026): "50/50", weak against aggressive early lobbies ([TOTM tier list Aug 2026][yt-totm-tier-aug]).
  - Vyper made a Grandmaster Aztec guide on 2026-06-21 ([YouTube Vyper Aztecs][yt-vyper-aztec]).
  - Warlockmomo (Jan 2026, pre-overhaul) said Aztecs had been heavily nerfed ([YouTube Warlockmomo dwarves][yt-wm-dwarves]).

### Gulfang (Dragon)
- **Engine:** Devour feeds allies' stats into a Dragon, and Death effects spawn new Dragons. Ancestral Noxious Drake passes on half its damage when it dies ([arcanerushed /dealers/gulfang][ar-gulfang]).
- **Positioning:** keep the Dragon you are growing in the back until it is large. Leave 1–2 slots open for multi-summons, and pair Death chains with Double-Trouble Bjorn ([arcanerushed /dealers/gulfang][ar-gulfang]).
- **Lines:** Devour Shop, Devour Combat, Death Summon ([arcanerushed /dealers/gulfang][ar-gulfang]).
- **Top heroes:** Drankariff, Slythor the Feastmaster and Xavrok (all A), then Master Bakken and Varnak Ashbeard (B) ([arcanerushed /dealers/gulfang][ar-gulfang]).
- **S-grade cards:** Ancestral Noxious Drake, Overcharged Voltara, Funkadelic Noxious Drake ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Take On The Moon (Aug 2026) put Dragons in "META" ([TOTM tier list Aug 2026][yt-totm-tier-aug]).
  - Vyper (2026-11-27) says Shop Devour Dragons are fun and can post big numbers but aren't the best build ([YouTube Vyper dragons][yt-vyper-dragons]).

### Mortimer (Undead)
- **Engine:** each Undead death buffs all Undead, including those in the shop and in hand. Cursed units die after attacking, which sets off the death payoffs on purpose. Baron Von Buffed chains copies of itself ([arcanerushed /dealers/mortimer][ar-mortimer]).
- **Positioning:** Cursed units in slots 1–2 and a buff-holder in the back. For Zombies, keep the summoners in the back with Zombie Seti in slot 6. Stat-donors such as Riptide Reaver need to die first, so give them Taunt or Cursed ([arcanerushed /dealers/mortimer][ar-mortimer]).
- **Lines:** Overflow, Damaged, Cursed, Zombies (the Season 7 package), Death Stack ([arcanerushed /dealers/mortimer][ar-mortimer]).
- **Top heroes:** Viktor Soul (S), Hexa Swampsigh and Bramblehorn (A), then Cryptomancer and Leroy Soulfyre (B) ([arcanerushed /dealers/mortimer][ar-mortimer]).
- **S-grade cards:** Baron Von Buffed, Spider Queen Syphi, Madame Ghoulish ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Take On The Moon (Aug 2026) put Mortimer in "unplayable" ([TOTM tier list Aug 2026][yt-totm-tier-aug]).
  - That changed later. Vyper's 2026-10-16 balance video is titled "Undead Are Back" ([Vyper balance update][yt-vyper-balance]).
  - Play Store reviewers complain that Zombie lineups are hard to stop (2–4 per lobby, reaching about 300/300 early) ([Google Play listing][play]).
  - An App Store reviewer (2026-10-29) calls Undead the current problem faction ([App Store reviews RSS][ios-rss]).
  - Take On The Moon has an "Infinite Syphi swarm" video and a "Zombie Shelob Syphi 10,000+ damage" video ([YouTube TOTM][yt-totm-search]).

### Fiddle (Goblin)
- **Engine:** a front wall of Traps, brought back with Revive. Apex Dodo gives the next Trap double damage and Revive. Confused and Poisoned are Goblin-only debuffs ([arcanerushed /dealers/fiddle][ar-fiddle]).
- **Positioning:** Traps in front, where they are attacked. Debuffers go behind the wall. For the Naughty Spanker trick, put the golden Shroomer front-left ([arcanerushed /dealers/fiddle][ar-fiddle]).
- **Lines:** Traps, Poison, Heckle ([arcanerushed /dealers/fiddle][ar-fiddle]).
- **Top heroes:** Barbarian Jordani and Rorik Goldvein (A), then Ritualist Riona, Doge Orin and Arcane Alchemist (B) ([arcanerushed /dealers/fiddle][ar-fiddle]).
- **S-grade cards:** Apex Dodo, Rampant-Ref Dodo ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Take On The Moon (Aug 2026) put Goblins in "META" ([TOTM tier list Aug 2026][yt-totm-tier-aug]).
  - A Play Store reviewer says that at high rank, results come down to whether anyone in the lobby is playing Goblins ([Google Play listing][play]).
  - Vyper's Goblin guide (2026-06-05) focuses on trap spam ([YouTube Vyper Goblins][yt-vyper-goblins]).
  - Ghost03 (2026-07-14, Spanish) shows a Goblin deck he says dominated Season 4 ([YouTube Ghost03][yt-ghost-goblin]).
  - arcane-builds (Mar 2026, pre-overhaul) had "Fiddle Scam" in S tier ([arcane-builds tier list][ab-tiers]).

### Elyra (Arcanist), new in Season 8
- **Engine:** Focus Spells come back to your hand every turn. Casting them sets off Channel(X) payoffs and per-spell scalers: Spellweaver Beatrix, Harmonic Astrolabe, Core-Crystal Astrolabe (makes the buffs permanent), Strix and Auraweaver ([arcanerushed /dealers/elyra][ar-elyra]).
- **Positioning:** Piercing units (Strix, Talos, Lightweaver Ambrose) want the column with the most enemies lined up. Row-based buffers go in the same row as the units they buff. Taunt on Talos and Binder Ambrose holds the front. Seeker and August Ambrose pass damage to your weakest unit, so that unit should be one worth buffing ([arcanerushed /dealers/elyra][ar-elyra]).
- **Top heroes:** Sir Hoots, Astrid and Mentor Hans (all A), then Professor Cogglethorp and Dean Crystallos (B) ([arcanerushed /dealers/elyra][ar-elyra]).
- **S-grade cards:** Spellweaver Beatrix, Harmonic Astrolabe, Astral Zephyr ([arcanerushed planner data][ar-home]).
- **Creator opinions:**
  - Vyper's "Easiest Arcanist Build, Only Epics" (2026-11-01) is a practice build that uses only Epic cards, meant for players without Legendaries ([YouTube Vyper Arcanist][yt-vyper-arcanist]).
  - Take On The Moon says Season 8 Arcanists turned the meta upside down. Its Nov 2026 tier list description gives no ranks ([TOTM tier list Nov 2026][yt-totm-tier-nov]).

## 14. Tier lists side by side (all opinion)

| Source and date | Top | Bottom | Notes |
|---|---|---|---|
| Take On The Moon, 2026-08-08 ([link][yt-totm-tier-aug]) | META: Goblins, Ninjas, Dragons. Playable: Brimlet, Gorm, Thunk | 50/50: Tuck, Barmund, Mimi, Xochi. Unplayable: Jingle Jack, Roni, "Vaelor", Mortimer | Low confidence; Mortimer was later buffed |
| Take On The Moon, 2026-11-18 ([link][yt-totm-tier-nov]) | ranks not in the description | — | Season 8, Arcanist meta |
| Warlockmomo, 2026-01-21 ([link][yt-wm-dwarves]) | 1. Dwarves/Gnomes, 2. Dragons, 3. Demons | Aztecs nerfed | Pre-overhaul |
| arcane-builds.com, 2026-03-27 ([link][ab-tiers]) | S: Fiddle Scam, Saya Ninja with Pocket Dragon, Xochi Gnomes with Undeads, Thunk Scam Demons, Barmund Dwarves, Xochi Orcs (Summon) | C: Jingle Jack Pirates | Pre-overhaul "dealer + race" combos; out of date |
| arcanerushed hero grades ([link][ar-home]) | S heroes: Grimgut Skullcleaver, Yuri Doomhammer, Frostgild, The Golden Sentinel, Viktor Soul | — | Voted each season by owners |
| App/Play Store complaints ([iOS][ios-rss]; [Play][play]) | Repeatedly called oppressive: Goblins, Dwarves (incl. Baewatch), Zombie Undead | — | Pre-overhaul complaints were about Dwarves |

## 15. Conflicts and open questions

- **Dealer model.** Pre-overhaul sources (TapTap, the 2025 Steam guide, Warlockmomo, arcane-builds, older App Store reviews) describe one dealer offering several races. The current official model is one fixed faction per dealer, with 3 of your 7 drawn at random ([official Overhaul FAQ][wiki-overhaul]). Use only the current model in the guide.
- **"Vaelor".** Take On The Moon names a dealer "Vaelor" (Aug 2026 tier list; Baewatch tier list) that is not in the official dealer list, which has 14 dealers ([TOTM tier list Aug 2026][yt-totm-tier-aug]; [TOTM Baewatch tier list][yt-totm-baewatch]). It may be a renamed dealer or an error in the description; don't use it.
- **Bjorn nerf.** Vyper mentions a Bjorn nerf in October 2026 ([Vyper balance update][yt-vyper-balance]), yet arcanerushed still builds around Double-Trouble Bjorn. Check the current card text.
- **Pity.** The official FAQ says 15 packs for a Legendary; one reviewer says 40 packs, or 20 before a change. Unresolved ([official Overhaul FAQ][wiki-overhaul]; [App Store reviews RSS][ios-rss]).
- **Income cap and streaks.** The 10-coin cap is from an older Steam snippet, and the "10 Gold Rule" and win/loss streaks from Take On The Moon are unexplained. Check these against the official beginner guide before publishing any number ([Steam discussions][steam-disc]; [TOTM How To Play][yt-totm-howto]).
- **Shop pool scope.** Vyper says there are 6 copies of each card. Whether the pool is per player or shared, given async opponents, is unconfirmed ([Vyper 10 tips][yt-vyper-10tips]).
- **Dealer Dungeons and the Club Shop.** Vyper mentions both, but neither appears in the official wiki bundle. Confirm in game what they are ([Vyper 10 tips][yt-vyper-10tips]).

## Sources

- arcanerushed.app ([home, rules, dealer academy, codex][ar-home]; [/guide][ar-guide]; dealer pages: [thunk][ar-thunk], [roni][ar-roni], [jinglejack][ar-jj], [barmund][ar-barmund], [gorm][ar-gorm], [saya][ar-saya], [tuck][ar-tuck], [brimlet][ar-brimlet], [mimi][ar-mimi], [xochi][ar-xochi], [gulfang][ar-gulfang], [mortimer][ar-mortimer], [fiddle][ar-fiddle], [elyra][ar-elyra]). Fetched 2026-12-03.
- arcanerushbook ([site][book]), arcane-builds.com ([build tiers][ab-tiers]).
- Official wiki ([home][wiki-home]; [beginner guide][wiki-beginner]; [overhaul FAQ][wiki-overhaul]). Used only for context and fact-checking.
- Steam ([guide "Lost? Here's your map."][steam-guide]; [discussions][steam-disc]). Only search snippets were available.
- TapTap ([reviews][taptap-reviews]; [post 6091933][taptap-6091933]).
- App Store ([customer reviews RSS, US/GB/AU/CA/DE/FR][ios-rss]), Google Play ([listing with embedded reviews][play]).
- YouTube (titles and descriptions only):
  - Vyper: [10 tips][yt-vyper-10tips], [multifaction][yt-vyper-multi], [S9 relics][yt-vyper-s9], [balance update][yt-vyper-balance], [new season][yt-vyper-newseason], [Aztecs][yt-vyper-aztec], [Ninjas][yt-vyper-ninja], [Pirates][yt-vyper-pirates], [Goblins][yt-vyper-goblins], [Dragons][yt-vyper-dragons], [Arcanist][yt-vyper-arcanist], [Elves][yt-vyper-elves].
  - Take On The Moon: [tier Aug][yt-totm-tier-aug], [tier Nov][yt-totm-tier-nov], [How To Play][yt-totm-howto], [Baewatch tiers][yt-totm-baewatch], [search][yt-totm-search].
  - Others: [Toto Elf][yt-toto-elf], [Apex Dwarf][yt-apex-dwarf], [Ghost03 Goblins][yt-ghost-goblin].
  - Warlockmomo: [dragons][yt-wm-dragons], [demons][yt-wm-demons], [pirates][yt-wm-pirates], [dwarves][yt-wm-dwarves], [undead combo][yt-wm-undead-joke].
  - Maverick HSBG: [Orc][yt-mav-orc], [Nord][yt-mav-nord].

[ar-home]: https://arcanerushed.app/
[ar-guide]: https://arcanerushed.app/guide
[ar-thunk]: https://arcanerushed.app/dealers/thunk
[ar-roni]: https://arcanerushed.app/dealers/roni
[ar-jj]: https://arcanerushed.app/dealers/jinglejack
[ar-barmund]: https://arcanerushed.app/dealers/barmund
[ar-gorm]: https://arcanerushed.app/dealers/gorm
[ar-saya]: https://arcanerushed.app/dealers/saya
[ar-tuck]: https://arcanerushed.app/dealers/tuck
[ar-brimlet]: https://arcanerushed.app/dealers/brimlet
[ar-mimi]: https://arcanerushed.app/dealers/mimi
[ar-xochi]: https://arcanerushed.app/dealers/xochi
[ar-gulfang]: https://arcanerushed.app/dealers/gulfang
[ar-mortimer]: https://arcanerushed.app/dealers/mortimer
[ar-fiddle]: https://arcanerushed.app/dealers/fiddle
[ar-elyra]: https://arcanerushed.app/dealers/elyra
[book]: https://arcanerushbook.vercel.app/
[ab-tiers]: https://arcane-builds.com/build-tiers
[wiki-home]: https://wiki.arcanerush.geargames.com/
[wiki-beginner]: https://wiki.arcanerush.geargames.com/guide/beginner
[wiki-overhaul]: https://wiki.arcanerush.geargames.com/guide/overhaul-faq
[steam-guide]: https://steamcommunity.com/sharedfiles/filedetails/?id=3446953232
[steam-disc]: https://steamcommunity.com/app/3039040/discussions/
[taptap-reviews]: https://www.taptap.io/app/33580881/review
[taptap-6091933]: https://www.taptap.io/post/6091933
[ios-rss]: https://itunes.apple.com/us/rss/customerreviews/page=1/id=6448436365/sortby=mosthelpful/json
[play]: https://play.google.com/store/apps/details?id=com.alleylabs.battlegrounds&hl=en
[yt-vyper-10tips]: https://www.youtube.com/watch?v=OkQWhziFjZs
[yt-vyper-multi]: https://www.youtube.com/watch?v=kuKZzmSlUIo
[yt-vyper-s9]: https://www.youtube.com/watch?v=PynLkkCdwBo
[yt-vyper-balance]: https://www.youtube.com/watch?v=4gRHhKNINZA
[yt-vyper-newseason]: https://www.youtube.com/watch?v=_e1DwYmIY74
[yt-vyper-aztec]: https://www.youtube.com/watch?v=4FbbPY8LfnM
[yt-vyper-ninja]: https://www.youtube.com/watch?v=BdHwFY5YsJU
[yt-vyper-pirates]: https://www.youtube.com/watch?v=kqIHJRvSWus
[yt-vyper-goblins]: https://www.youtube.com/watch?v=L4PB32oKbVA
[yt-vyper-dragons]: https://www.youtube.com/watch?v=xiSIY24RqxY
[yt-vyper-arcanist]: https://www.youtube.com/watch?v=iGP3o5aHTzE
[yt-vyper-elves]: https://www.youtube.com/watch?v=icB20F45Nys
[yt-totm-tier-aug]: https://www.youtube.com/watch?v=itTfHsxVgJs
[yt-totm-tier-nov]: https://www.youtube.com/watch?v=fE0CEq_EVdI
[yt-totm-howto]: https://www.youtube.com/watch?v=EaJpL_AItw0
[yt-totm-baewatch]: https://www.youtube.com/watch?v=yJA5aWHQJHs
[yt-totm-search]: https://www.youtube.com/@TakeOnTheMoon
[yt-toto-elf]: https://www.youtube.com/watch?v=6f4WH3MmVKc
[yt-apex-dwarf]: https://www.youtube.com/watch?v=7mb0H60Y5ww
[yt-ghost-goblin]: https://www.youtube.com/watch?v=wH5zlcvL6TE
[yt-wm-dragons]: https://www.youtube.com/watch?v=0-Q18a_b9_g
[yt-wm-demons]: https://www.youtube.com/watch?v=QQmMC6PUiqE
[yt-wm-pirates]: https://www.youtube.com/watch?v=Cgld7jjD6w4
[yt-wm-dwarves]: https://www.youtube.com/watch?v=l_-HoQghBxg
[yt-wm-undead-joke]: https://www.youtube.com/watch?v=7VaT3qmDt0o
[yt-mav-orc]: https://www.youtube.com/watch?v=V-S9rBXpQos
[yt-mav-nord]: https://www.youtube.com/watch?v=8fb39v-Ir4Y
