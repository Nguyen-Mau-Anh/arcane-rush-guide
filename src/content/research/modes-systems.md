---
title: Modes, Systems & Progression (research notes)
summary: Sourced research on every game mode, the progression and collection systems, currencies, monetisation, the 2026 overhaul, and platforms and cross-play in ARCANE RUSH: Auto Battler.
order: 10
---

# Modes, Systems & Progression (research notes)

These are working notes for the guide's writers. Every claim links to its source. The wording is our own: rules are paraphrased, and community material is summarised, never copied.

**Confidence tags**

- **[O]** Official. The Gear Games wiki (`wiki.arcanerush.geargames.com`, read from the data extracted locally from its JS bundle), the official @ArcaneRushh X account, or the official store listings.
- **[P]** Press or partner coverage: PC Gamer (sponsored), Pocket Gamer, BlueStacks, NextBigGames.
- **[C]** Community or aggregator: YouTube titles, Steam forum threads, SteamPeaks, Playtracker, app-store mirrors. Treat these as unverified.
- **[I]** Our own inference from timestamps or other data. It is marked so it can be checked later.

The official wiki is a single-page app. Its guide text lives inside the JS bundle we downloaded, so wiki claims below cite the wiki route the text renders on, for example `https://wiki.arcanerush.geargames.com/guide/beginner`.

> **Era warning.** The game had a full **overhaul in spring 2026**, when the season count restarted at "Season 1: New Beginning" (see [patch-history](./patch-history)). Some pages on the official wiki still carry text from before the overhaul. Each section below says which era it describes.

---

## 1. Identity and platforms

| Item | Value | Source |
|---|---|---|
| Current store title | **ARCANE RUSH: Auto Battler** | [O] [App Store](https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365), [O] [Google Play](https://play.google.com/store/apps/details?id=com.alleylabs.battlegrounds) |
| Earlier title | **ARCANE RUSH: Battlegrounds**, used at the global launch in 2024. The wiki home banner still says "Battlegrounds". | [P] [BlueStacks launch post, 21 Oct 2024](https://www.bluestacks.com/blog/news/arcane-rush-global-launch-en.html); [O] wiki home `https://wiki.arcanerush.geargames.com/` |
| Steam title | "Arcane Rush" (app 3039040) | [O] [Steam store](https://store.steampowered.com/app/3039040/Arcane_Rush/) |
| Developer / publisher | Gear Games Inc. (App Store seller: GEAR GAMES INC.). The Android package id `com.alleylabs.battlegrounds` keeps an older "AlleyLabs" prefix, and TapTap still lists AlleyLabs. | [O] [App Store](https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365); [C] [TapTap](https://www.taptap.io/jp/app/33580881) |
| Studio | A Vietnamese studio with more than 15 years of mobile co-development work. Credits include Marvel Strike Force, WWE Champions and Angry Birds Match. | [P] [NextBigGames, 25 Dec 2025](https://nextbiggames.com/2025/12/25/gear-games-raises-5m-to-scale-card-battler-arcane-rush-with-metica-support/) |
| iOS / iPadOS | iOS 15.0 or later. Also runs on Apple-silicon Macs (macOS 12+, M1 or later) as "Designed for iPad", not verified for macOS. 1.1 GB. English only. Rated 13+. | [O] [App Store](https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365) |
| Android | Google Play, 500K+ downloads. Rated 16+ on the Play PC page for "Users interact" and "In-game purchases (includes random items)". | [O] [Google Play (PC store page)](https://play.google.com/pc-store/games/details?id=com.alleylabs.battlegrounds&hl=en_IE) |
| PC | Steam, released **10 Feb 2025**. | [O] [@ArcaneRushh "officially arrived on PC", 10 Feb 2025](https://x.com/ArcaneRushh/status/1888913905520681193); [C] [SteamPeaks](https://steampeaks.com/app/3039040/arcane-rush/patches), [C] [Playtracker](https://playtracker.net/insight/game/111045) |
| Business model | Free to play with in-app purchases. | [O] [App Store](https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365); [P] [PC Gamer](https://www.pcgamer.com/games/speedy-card-battler-arcane-rush-has-just-launched-a-new-gauntlet-mode) |
| Live patch shown by wiki | `patchVersion 2.8.2`, `factionsCount 14`, `cardsCount 1609`. These are constants in the wiki bundle. | [O] wiki home `https://wiki.arcanerush.geargames.com/` |

### Cross-play and cross-progression

- **One shared player pool.** Matchmaking is asynchronous: you fight recorded teams from other players' finished runs, and your own finished team is stored on the server for others to fight. Nothing on the wiki splits this pool by platform. **[I]** The wiki does not say outright that there is one pool across platforms. It is the natural reading. **[O]** [Beginner guide → Matchmaking](https://wiki.arcanerush.geargames.com/guide/beginner)
- **Cross-progression between mobile and PC.** Gear Games published an "Account Sync Guide" on the day the game reached Steam, so the same progress can be used on both. **[O]** [@ArcaneRushh, 10 Feb 2025](https://x.com/ArcaneRushh/status/1888935956868481126)
- **How players link accounts.** A Steam forum thread reports linking the mobile account to a **Gear Games ID** and then signing in with that ID on Steam. **[C]** [Steam discussion "Cross Save?"](https://steamcommunity.com/app/3039040/discussions/0/601895917151381783/) (seen in a search snippet only; the page itself could not be fetched)
- **Steam tags.** Search snippets say Steam lists the game with "Cross-Platform Multiplayer" and Steam Deck status "Playable". **[C]** These could not be checked directly because the Steam store page did not load from our research environment.
- **Support form.** The wiki contact form offers the platforms Android, iOS and Steam. **[O]** `https://wiki.arcanerush.geargames.com/about/contact-us`

---

## 2. The core mode: a standard run (Battlegrounds)

This is the only mode the official beginner guide covers in full. **[O]** All points in this section come from the [Beginner guide](https://wiki.arcanerush.geargames.com/guide/beginner) unless another source is given.

**Format**

- 16 players per run. You fight a series of 1-vs-1 battles, and the last player left wins.
- Each round alternates a **Recruit Phase** (shopping) with a **Combat Phase** (auto-battle).

**Group Stage**

- You are in a group of 8 (you plus 7 others) for 5 rounds.
- A win scores 3 points, a draw 1 and a loss 0.
- The top 4 advance. The other four are knocked out.

**Final Stage**

- Every finalist starts with 3 Hearts.
- Only a loss costs a Heart; wins and draws cost nothing.
- A player at 0 Hearts is eliminated, and the last one standing wins.

**Dealers in a run**

- You equip 7 faction Dealers plus 1 neutral Dealer.
- Each faction Dealer is one fixed faction with 20 units, plus its own exclusive heroes.
- The game picks 3 of your 7 factions at random for each run. Only those 3 factions and the neutral units appear in the shop.
- The neutral Dealer has no heroes and no relics. Jingle Jack is currently the only one, so he is locked into every lineup. **[O]** [Overhaul FAQ](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)

**Economy**

- You start with 3 coins and get one more coin per turn.
- Every unit costs 3 coins and sells for 1.
- The shop pool holds 6 copies of each unit. Buying a unit takes a copy out of the pool, and selling returns it.
- A refresh costs 1 coin and shows 3 new units.
- Freezing keeps the current offer for your next Recruit Phase.
- The shop starts at Tier 1. Each tier upgrade costs coins, and that cost falls by 1 for every turn you skip upgrading. An upgraded shop offers its own tier and every tier below it.

**Hand**

- You can hold 6 cards, units and spells combined.
- Any card you receive while your hand is full is destroyed.

**Combat**

- Teams fight until one side has no units left. If both last units die together, the round is a draw.
- The side with more units on the board attacks first. A tie on unit count is settled at random.
- Units act in slot order 1 to 6, top-left to bottom-right. The same order also decides when Kickstart and End Turn effects trigger.
- A back-row unit cannot be attacked while the unit in front of it is alive.

**Golden units**

- Three copies of the same unit merge automatically into a Golden version. It keeps the stats of the two strongest copies and gets a stronger ability.
- Putting a Golden unit on the board gives you a Discover spell for your shop tier + 1: pick 1 of 3 units.

**Relics in a run**

- Relics come in Tiers 2 to 5 and are equipped per faction.
- Each time you upgrade the shop to a new tier, you choose one relic of that tier from the ones you equipped.
- The guide still says relics unlock "at Silver IV with Fiddle". **[I]** That line probably predates the overhaul, because Fiddle is now the Goblin Dealer that was added in June 2026.

**Stat rules**

- Stats gained in the Recruit Phase last for the whole run.
- Stats gained in combat last only for that combat, unless the card says the gain is permanent.
- "This Game" counts everything since the run started. "This Turn" counts only the current phase.

**Copy wording**

- *Plain copy*: the non-golden base card.
- *Plain golden copy*: the golden base card.
- *Copy*: the base card, made golden if the original was golden.
- *Exact copy*: copies everything.

**Balance patches and saved teams.** The server deletes recorded teams within about 30 minutes of a balance patch going live, so you never fight a board built under old numbers. **[O]** [Beginner guide → Matchmaking](https://wiki.arcanerush.geargames.com/guide/beginner)

**Spells in standard runs.** The official Spells codex says spells are used in **Clan War and Gauntlet**. It does not list ranked runs. **[O]** `https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Spells`. The season data shows that all players share a pool of 18 spells that changes each season. From June 2026 the pool also turns over every week ([patch-history](./patch-history), *Spell rotations*).

**Press descriptions**

- Battles take roughly 10 to 15 minutes and are asynchronous. **[P]** [PC Gamer](https://www.pcgamer.com/games/speedy-card-battler-arcane-rush-has-just-launched-a-new-gauntlet-mode)
- There is no time pressure, a run can be paused and resumed, and the game plays one-handed in portrait. **[P]** [BlueStacks, 21 Oct 2024](https://www.bluestacks.com/blog/news/arcane-rush-global-launch-en.html)

---

## 3. Ranked play: Ranked Path, Divisions and Leagues

**Ranked Path**

- After the overhaul, ranked progress follows a **Ranked Path** divided into **Divisions**. Reaching some Division thresholds unlocks new Dealers. **[O]** [Overhaul FAQ → Dealers](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)
- The overhaul added more Divisions. The FAQ says this gives steadier progress and more frequent milestones. **[O]** [Overhaul FAQ → Misc](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)

**Season reset**

- A **soft reset** happens at each season start (monthly since the overhaul). **[O]** [Overhaul FAQ → Seasons & New Content](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)
- Players at **Masters League** or above go back to **Masters 10** in trophies.
- Players below Masters keep their rank.
- Collections and every other kind of progress carry over between seasons.

**Ranked resources** named by the official Code of Conduct as things that can be taken back if earned through exploits: **Trophies** and **Rank Points** (also Gems and Gold). **[O]** [Code of Conduct](https://wiki.arcanerush.geargames.com/about/code-of-conduct)

**Store wording.** The App Store and Google Play text sells this as climbing the ranks to become "Arena champion". **[O]** [App Store](https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365)

**Pre-overhaul rank names.** Before the overhaul, community videos mention "Grandmaster" and "Master" ranks and a "Top 10 Arena" ladder. **[C]** These are video titles in the wiki's own video list, for example `0nF9Mz10ic4`, March to June 2025.

**Not yet confirmed:** the full list of Divisions and Leagues, trophy gains and losses per placement, and season-end ranked rewards. We found no official source for these, so the guide should leave them out or mark them as unknown.

---

## 4. Gauntlet

### Pre-overhaul Gauntlet (2025)

PC Gamer's sponsored feature describes the original mode. **[P]** [PC Gamer](https://www.pcgamer.com/games/speedy-card-battler-arcane-rush-has-just-launched-a-new-gauntlet-mode). The article is undated; it says the mode had launched "last week".

- You were matched 1-vs-1 against about 50 players of similar rank on a global leaderboard.
- Two runs were played against the same opponent with identical cards.
- The result was settled in a final battle at the end of the day.
- There were no rematches.
- Rewards included weekly clan chests, which improved with placement.

**[C]** Gauntlet videos appear in June 2025 ("DUEL EPIQUE … | Gauntlet") and September 2025 ("23K PIRATE IN GAUNTLET"), so the mode was live by mid-2025. The wiki's video list holds these entries.

### Removal and redesign (2026)

- **Removed at the overhaul.** The FAQ says Gauntlet was **removed** and fully redesigned, with its return planned for **Season 2**. **[O]** [Overhaul FAQ → Misc](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)
- **Why it was redesigned.** According to the FAQ, the rework cuts the time a run demands and fixes unfair matchmaking and inactive opponents.
- **Wiki placeholder.** The official Gauntlet guide page still shows only "**Coming May 1st, 2026**", which is the first day of Season 2. Its code does reserve sections called "Gauntlet Structure" and "Gauntlet Leaderboards". **[O]** `https://wiki.arcanerush.geargames.com/guide/gauntlet`
- **Spells.** Gauntlet uses the seasonal spell pool. **[O]** Spells codex
- **A 30-day event?** A community video is titled "Arcane Rush Season 3 Gauntlet Day 7/30". **[C]** [YouTube SQX3-T6i4FY](https://www.youtube.com/watch?v=SQX3-T6i4FY). This could mean a 30-day Gauntlet event in June 2026, but no official source confirms it.

**Not yet confirmed:** the rules of the new Gauntlet (entry, length, rewards). The guide should keep its Gauntlet page marked "pending official guide".

---

## 5. Clans and Clan War

All rules below are from the official [Clan War guide](https://wiki.arcanerush.geargames.com/guide/clan-war) **[O]** unless another source is given.

**Clans and medals**

- Clans compete on a Clan War leaderboard.
- Wins earn **War Medals**. Medals set your global position and also how strong your next opponents are.

**Entry**

- At least **15 active members** must register.
- Registration closes once a war starts.

**Schedule**

- Two wars a week, each spread over 3 days.
- **Preparation Phase**: 45 hours.
- **War Day**: 23 hours.

**Preparation**

- Each player gets up to **3 Prep Runs**, and each run saves a team.
- A used Dealer goes on cooldown. The guide calls this "once per week". The FAQ calls it once "for the remainder of that war". The guide should flag this conflict.
- Prep Run lobby difficulty for a Dealer follows the average rank, with that Dealer, of the enemy clan's players.
- Dealer Spells are drawn every other turn, up to 6 per run.
- Afterwards you choose your best team as your **Defense Team**. Every saved team, the defense team included, can also attack.
- When preparation ends:
  - defenses lock,
  - players with no Prep Run are dropped from the war,
  - any run still in progress is forfeited.

**Lineup after the overhaul.** For Clan War you pick **9 faction Dealers plus 1 neutral**. Each Prep Run draws 3 factions at random from that pool. **[O]** [Overhaul FAQ → Clans](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)

**War Day**

- Each attack costs 1 **War Energy**. Players get 6 in total: 3 at the start and 3 more at halftime.
- Each saved team can attack up to 3 times.
- You may attack any enemy defense that is not already beaten or currently under attack.
- Damage on a defense team carries over between attackers until the team falls.
- On defense teams:
  - "Once per Combat" counters reset only when the team is wiped,
  - **Kickstart** fires only on the first attack, or after a reset.

**Resets**

- At halftime, every dead defense on both sides comes back in its starting state.
- If all of a clan's defenses are dead, that clan's defenses reset immediately.
- Teams that are still alive keep their damage.

**War Score**

- Each defense team is worth a share of the score based on its power relative to the clan's other defenses.
- Attackers earn **Initial Unit Score** for each original enemy unit killed. Summoned units do not count.
- Attackers earn **Victory Score** for wiping a team completely.

**Matchmaking**

- Clans are paired by similar War Medal totals.
- You will not face the same clan again within 3 consecutive wars.
- When Clan War launched, each clan's starting medals came from its total power across all Dealers.

**Rewards**

- Participation rewards go to players who use all their Prep Runs and all their War Energy.
- The winning clan earns Victory rewards.
- Season-end rewards depend on leaderboard placement.

**Overhaul changes to clans** **[O]** [Overhaul FAQ → Clans and Clan Wars](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)

- **Clan Donations were removed.** The FAQ says the new resource system has nothing that works well as a donation.
- **Bonus starting medals.** Season 1 was too short for a meaningful Clan War ladder, so top clans received extra initial War Medals.
- **Cosmetic rewards.** Season-end clan rewards moved toward cosmetics, to stop top clans snowballing on resources. A new cosmetics system was planned for "Season 2 or 3".

**Launch coverage.** In October 2024, clans, global leaderboards and clan wars were already part of the launch description. **[P]** [BlueStacks](https://www.bluestacks.com/blog/news/arcane-rush-global-launch-en.html)

---

## 6. PvE: Dungeons and Co-op

- **Dungeons at the overhaul.** "PVE dungeons" were one of the four headline features of the overhaul. **[O]** [@ArcaneRushh "Season 1: NEW BEGINNING", 13 Apr 2026](https://x.com/ArcaneRushh/status/2043556704516989115)
- **Dungeon levels.** A player reply to that post mentions a hard dungeon at "level 17", which suggests numbered dungeon levels. **[C]**
- **Roadmap.** A pinned @ArcaneRushh post, reportedly dated 24 Aug 2026, lists upcoming work on Dealer Skins, Dungeons, **Co-op PvE** and an updated Pity System. **[O]**, seen through a search snippet only: [@ArcaneRushh profile](https://x.com/ArcaneRushh). The date could not be checked.
- **Official wiki.** The wiki has no Dungeon or Co-op guide; the bundle contains no "Dungeon" text at all.

**Not yet confirmed:** dungeon structure, rewards and energy or entry costs. Leave these out until an official source appears.

---

## 7. Collection and account progression (after the overhaul)

### 7.1 Dealers (factions)

- **14 Dealers** on the wiki, with **13 factions plus Neutral**. **[O]** wiki dealer data `_Ml` and the header menu:

| Dealer | Faction | Internal id | Has relics | Source |
|---|---|---|---|---|
| Thunk | Orc | SK_1 | yes | [O] |
| Roni | Elf | SK_2 | yes | [O] |
| Jingle Jack | Neutral | SK_3 | **no** (Neutral) | [O] |
| Fiddle | Goblin | SK_4 | yes (from Jun 2026) | [O] |
| Brimlet | Demon | SK_5 | yes | [O] |
| Saya | Ninja | SK_7 | yes | [O] |
| Gorm | Nord | SK_8 | yes | [O] |
| Tuck | Pirate | SK_9 | yes | [O] |
| Barmund | Dwarf | SK_10 | yes | [O] |
| Gulfang | Dragon | SK_12 | yes | [O] |
| Xochi | Aztec | SK_14 | yes | [O] |
| Mimi | Gnome | SK_15 | yes | [O] |
| Mortimer | Undead | SK_16 | yes | [O] |
| Elyra | Arcanist | SK_17 | yes (from Nov 2026) | [O] |

- **Before vs after.** Before the overhaul, Dealers were seasonal characters that you **upgraded**; a Steam reviewer mentions "upgrading your innkeeper". They were not tied to one faction. The overhaul made them "faction-focused" and let players build their own 8-Dealer squad. **[O]** [@ArcaneRushh, 13 Apr 2026](https://x.com/ArcaneRushh/status/2043556704516989115); **[C]** Steam review snippet.
- **How to unlock a Dealer.** Meeting any one of three conditions unlocks it. **[O]** [Overhaul FAQ → Dealers](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)
  1. reach a set Division on the Ranked Path,
  2. open a set number of Packs, or
  3. open an Event Pack that contains that Dealer's cards.
- **Main Dealer.** This setting is cosmetic only. It sets who appears on your home screen and in the run shop, and it does not have to be in your active lineup. **[O]** FAQ
- **New Dealer cadence.** The plan was one new Dealer every quarter, each bringing a new faction and 80+ cards, starting in Season 3 (June 2026). **[O]** FAQ
  - The wiki data matches this: the Goblin (Fiddle) card pool is timestamped 1 Jun 2026, and the Arcanist (Elyra) pool 1 Nov 2026. **[I]** from `startTime` fields and the per-Dealer relic rotations.

### 7.2 Cards: units, versions and rarities

- **Unit slots.** Each Dealer has a fixed set of **20 units**. Every unit has **5 or more alternative cards** (versions), and you equip one version per unit on the Dealer's "UNITS" screen. **[O]** [Overhaul FAQ → Cards](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)
- **Card ids.** The wiki stores each version as `SK_<dealer>_<unit>_<version>`. Unit 7 of Roni, for example, has Windstrike Adept, Expert, Grandmaster and Boon. **[O]** wiki unit data `_He`
- **Card counts.** The wiki holds **1,754 unit records**: playable cards, golden counterparts linked by `associateCardId`, and summon tokens. **[O]**
  - Rarity: Common 167, Rare 305, Epic 388, Legendary 822, and 72 tokens with no rarity.
  - Shop tier: T1 342, T2 299, T3 332, T4 332, T5 449.
  - The home page constant is `cardsCount 1609`. **[I]** The two numbers differ because they count different things.
- **CARD QUICK EQUIP** equips your rarest owned card for every unit. On a tie it keeps the one already equipped. **[O]** FAQ
- **Unique art.** Not every card has its own art and name yet. Gear Games plans to add both over time. **[O]** FAQ
- **Release cadence.** Roughly **12 new cards every 2 weeks** from Season 2. This replaced the pre-overhaul model of one big content drop every 2 months. **[O]** FAQ. The wiki card timestamps show two drops per month: the 1st and mid-month. **[I]**

### 7.3 Heroes

- **546 hero records** on the wiki. **[O]** wiki hero data `_JK`
  - Rarity: Common 114, Rare 200, Epic 153, Legendary 79.
  - Ability type: 406 Passive, 140 Active. Each hero also has a `goldCost` field.
- **Dealer-specific.** Heroes belong to one Dealer. Exactly **5 heroes** must be equipped per Dealer, on its "HEROES" tab. A run only offers heroes from the 3 factions that were drawn. **[O]** FAQ
- **How to get them.** Mainly from **Hero Packs**, opened with **Hero Tokens**, plus various reward tracks. **[O]** FAQ
- **Rarity cap.** The overhaul raised the maximum hero rarity to **Legendary**, so the strongest former-Epic heroes could keep their power without nerfs. **[O]** FAQ

### 7.4 Relics and spells (no longer owned)

- **Removed from the collection.** The overhaul took away **buying, owning and upgrading Spells and Relics**. Both now rotate by season, and everyone gets the same set. **[O]** [Overhaul FAQ → Spells & Relics](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)
- **Old relic upgrades.** Before the overhaul, relics had upgrade levels named Scrap, Basic, Common, Rare, Epic, Legendary and Ancient, and some trigger counts changed by level. **[O]** wiki blocks `_ak` and `_QK`, relic ids `Relic_N_lvl2…lvl7`
- **Relic rotation now.** Each monthly relic rotation gives each Dealer with relics **4 relics**. Jingle Jack, as Neutral, gets none. **[O]** wiki `_K4`
- **Spell rotation now.** Each spell rotation holds **18 spells** with draw weights. **[O]** wiki `_D4`
- **Dealer Spells.** The wiki lists **167 Dealer Spells**: Basic 16, Common 16, Rare 23, Epic 44, Legendary 68. **[O]** wiki `_tC`

### 7.5 Packs, Shards and pity

- **Three pack types**: **Premium**, **Standard** and **Hero**. **[O]** FAQ → Cards
- **Duplicates.** A duplicate card turns into **Shards**, and higher rarity gives more. Shards are spent in each pack's own **Shard Shop**. Premium Shards, for example, come from Premium Packs and are spent in the Premium Shard Shop. **[O]** FAQ
- **Pity.**
  - Premium and Standard packs guarantee a **Legendary within 15 packs**.
  - The counter resets when that pack line gives a Legendary.
  - The counter carries over between different limited-time Premium packs.
  - Hero Packs have no pity.
  - **[O]** FAQ
  - An "updated Pity System" was announced later and its details are unknown. **[O]**, search snippet only
- **"UNOWNED" tag.** On a reward path or shop slot, this tag means the reward cannot be a duplicate. **[O]** FAQ
- **Drop rates.** These are shown in each pack's in-game **PACK INFO** popup. **[O]** FAQ
- **Event Packs.** The wiki lists 8 (dates in [patch-history](./patch-history)): Baewatch, Fire & Blood, World Cup, Iron Wyrm, Gainsville, Festival Of Frights, Player's Choice and Jingle Bell Brawl. **[O]** wiki `_BS`
  - The community planner marks Jingle Bell Brawl as the only one active in December 2026. **[C]** [arcanerushed.app](https://arcanerushed.app/)

### 7.6 Currencies and resources (named in official sources)

| Name | What we know | Source |
|---|---|---|
| **Gold** | Account currency, listed by the Code of Conduct as removable. It is separate from the in-run **coins** used in the shop. | [O] Code of Conduct, Beginner guide |
| **Gems** | Premium currency. The US App Store sells Gem bundles from **$2.99 to $19.99**. | [O] [App Store IAP list](https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365) |
| **Shards** (e.g. Premium Shards) | Made from duplicate cards and spent in Shard Shops. | [O] FAQ |
| **Hero Tokens** | Open Hero Packs. | [O] FAQ |
| **Trophies / Rank Points** | Ranked standing. | [O] Code of Conduct, FAQ |
| **War Energy** | 6 per war (3 at the start and 3 at halftime). | [O] Clan War guide |
| **War Medals** | Clan ladder score and matchmaking key. | [O] Clan War guide |

The overhaul also paid **compensation** for pre-overhaul progress. It was worked out from each player's collection and the resources they owned or had spent: Gold, Shards, Relics, Spells and so on. It was paid in **four weekly installments**. **[O]** [Overhaul FAQ → Compensation](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)

---

## 8. Monetisation summary

- **Passes.** The US App Store lists two passes: **Card Pass ($19.99)** and **Spell Pass ($14.99)**. **[O]** [App Store](https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365)
  - **[I]** The Spell Pass may date from before the overhaul, when spells were still owned. Its current contents are not confirmed. No official page describes either pass's reward track, so the guide should not invent tier counts.
- **Gems** are sold in 8 price points from $2.99 to $19.99. **[O]** App Store
- **Store disclosures.**
  - App Store: "Loot Boxes" and "Advertising". **[O]** App Store
  - Google Play: "In-game purchases (includes random items)". **[O]** Google Play
- **Funding.** Gear Games raised **$5M of non-dilutive funding** from Metica to scale Arcane Rush. Metica also provides user-acquisition and monetisation support. **[P]** [NextBigGames, 25 Dec 2025](https://nextbiggames.com/2025/12/25/gear-games-raises-5m-to-scale-card-battler-arcane-rush-with-metica-support/); headline also in [PocketGamer.biz](https://www.pocketgamer.biz/gear-games-secures-5m-to-scale-its-new-card-battler-arcane-rush/), which returned 403 to our fetcher.
- **Player sentiment.** Some Google Play reviews call the overhaul unfair to existing collections and older Gauntlet "pay to win". **[C]** These are individual reviews and are kept here only as context. They should not appear in the guide as fact.

---

## 9. The overhaul at a glance (Season 1 "New Beginning", 2026)

Official headline: "faction-focused Dealers, custom squads (any 8 Dealers), PvE dungeons, a brand-new card system". **[O]** [@ArcaneRushh, 13 Apr 2026](https://x.com/ArcaneRushh/status/2043556704516989115)

| Area | Before | After | Source |
|---|---|---|---|
| Dealers | Seasonal character Dealers you upgraded, not tied to one faction | One faction per Dealer. Squad of 7 factions + Jingle Jack (Neutral). Unlocked through Ranked Path, pack counts or Event Packs. | [O] FAQ; [O] X |
| Cards | Large drop every ~2 months | 20 units per Dealer, 5+ versions each. About 12 new cards every 2 weeks. | [O] FAQ |
| Heroes | Highest rarity Epic | Highest rarity Legendary. 5 per Dealer, from Hero Packs. | [O] FAQ |
| Relics and spells | Owned and upgradeable (Scrap → Ancient), purchasable | Not owned. Seasonal and shared by everyone. | [O] FAQ, wiki `_ak` |
| Seasons | Every ~2 months | Monthly, with a soft ranked reset (Masters and above go to Masters 10) | [O] FAQ; [P] PC Gamer / BlueStacks for the old cadence |
| Gauntlet | Live in 2025 | Removed, redesigned, due back in Season 2 (1 May 2026) | [O] FAQ, wiki Gauntlet page |
| Clans | Donations available | Donations removed. Clan War lineup of 9 factions + 1 Neutral. Season-end rewards lean cosmetic. | [O] FAQ |
| PvE | none documented | Dungeons. Co-op PvE on the roadmap. | [O] X |
| Ranked | Fewer divisions | More Divisions on a Ranked Path | [O] FAQ |
| Compensation | — | Four weekly installments based on prior value | [O] FAQ |

---

## 10. Rules of conduct (for an "About" or FAQ page)

- **Banned behaviour:**
  - abusive chat,
  - third-party tools,
  - exploiting bugs,
  - modified clients,
  - pretending to be Gear Games staff,
  - phishing,
  - abusing refunds,
  - false reports.
- **Penalties:** a warning, removal of resources (Gems, Gold, Trophies, Rank Points), a temporary suspension, or a permanent ban.
- **Public disclosure:** Gear Games may publicly name accounts it has penalised.

**[O]** [Code of Conduct](https://wiki.arcanerush.geargames.com/about/code-of-conduct)

---

## Open questions (do not fill without an official source)

1. **New Gauntlet** (since May 2026): rules, length, rewards.
2. **Dungeons and Co-op PvE**: structure, rewards, entry costs.
3. **Ranked**: the full Division and League ladder and the per-placement trophy table.
4. **Passes**: Card Pass and Spell Pass contents and season length.
5. **Clan War cooldown**: is a used Dealer locked "once per week" (guide) or "once per war" (FAQ)?
6. **Exact overhaul date**: the wiki rotation data starts 28 Mar 2026, but the official announcement is dated 13 Apr 2026.

## Sources

- Official wiki (bundle snapshot in `tools/.cache/wiki_bundle.js` and `tools/.cache/wiki_raw/`):
  - https://wiki.arcanerush.geargames.com/
  - https://wiki.arcanerush.geargames.com/guide/beginner
  - https://wiki.arcanerush.geargames.com/guide/overhaul-faq
  - https://wiki.arcanerush.geargames.com/guide/clan-war
  - https://wiki.arcanerush.geargames.com/guide/gauntlet
  - https://wiki.arcanerush.geargames.com/about/code-of-conduct
  - https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Spells
- Official X posts:
  - https://x.com/ArcaneRushh/status/1888913905520681193
  - https://x.com/ArcaneRushh/status/1888935956868481126
  - https://x.com/ArcaneRushh/status/2043556704516989115
  - https://x.com/ArcaneRushh/status/2044672137454321896
  - https://x.com/ArcaneRushh
- Stores:
  - https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365
  - https://play.google.com/store/apps/details?id=com.alleylabs.battlegrounds
  - https://play.google.com/pc-store/games/details?id=com.alleylabs.battlegrounds&hl=en_IE
  - https://store.steampowered.com/app/3039040/Arcane_Rush/
- Press:
  - https://www.pcgamer.com/games/speedy-card-battler-arcane-rush-has-just-launched-a-new-gauntlet-mode
  - https://www.pocketgamer.com/arcane-rush-battlegrounds/out-now
  - https://www.bluestacks.com/blog/news/arcane-rush-global-launch-en.html
  - https://nextbiggames.com/2025/12/25/gear-games-raises-5m-to-scale-card-battler-arcane-rush-with-metica-support/
  - https://www.pocketgamer.biz/gear-games-secures-5m-to-scale-its-new-card-battler-arcane-rush/
  - https://www.droidgamers.com/news/arcane-rush-battlegrounds/ (returned 403 to our fetcher; not used for facts)
- Community / aggregators:
  - https://steampeaks.com/app/3039040/arcane-rush/patches
  - https://playtracker.net/insight/game/111045
  - https://steamcommunity.com/app/3039040/discussions/0/601895917151381783/
  - https://www.taptap.io/jp/app/33580881
  - https://arcanerushed.app/
  - https://www.youtube.com/watch?v=SQX3-T6i4FY
