---
title: Patch & Season History (research notes)
summary: A dated timeline of ARCANE RUSH from its 2024 mobile launch through the Steam release, the pre-overhaul seasons, the 2026 overhaul, and the monthly seasons, new Dealers and event packs since then. Every entry is sourced.
order: 11
---

# Patch & Season History (research notes)

Confidence tags are the same as in [modes-systems](./modes-systems):

- **[O]** official
- **[P]** press
- **[C]** community or aggregator, unverified
- **[I]** our inference from data timestamps

We converted dates from the official wiki's Unix timestamps to UTC. Dates of X (Twitter) posts come from decoding each post's status id, which encodes the posting time; the decoded value is UTC.

> **Two season numberings.** Before April 2026 the game ran **two-month seasons**, which reached about **Season 10**. The spring-2026 **overhaul restarted the count** at "Season 1: New Beginning" and switched to **monthly** seasons. Always say which era a season number belongs to, for example "pre-overhaul S6" or "2026 S6".

---

## Quick reference: 2026 seasons (after the overhaul)

Season windows are the start and end times the official wiki uses for its monthly relic and spell rotations. **[O]** wiki `_K4` / `_D4`, also in `src/data/seasons.json`. Season numbers follow the FAQ's statements that "Season 2" is when Gauntlet returns (1 May) and "Season 3" is June, plus the community planner's "Season 9 started 2026-12-01". **[O]** FAQ; **[C]** [arcanerushed.app](https://arcanerushed.app/)

| 2026 Season | Window (UTC) | Headline content | Event pack(s) and card drops (wiki timestamps) |
|---|---|---|---|
| **S1 "New Beginning"** | 28 Mar → 1 May | The overhaul. 11 faction Dealers have relics, plus Jingle Jack (Neutral). | — |
| **S2 "Baewatch"** | 1 May → 1 Jun | Beach theme with summer Dealer outfits. Gauntlet was due back (1 May). | **Baewatch**: 16 cards on 1 May (Dwarf 8, Pirate 8), then 9 on 15 May (Orc, Elf, Aztec, 3 each) |
| **S3** | 1 Jun → 1 Jul | **First new Dealer: Fiddle (Goblin)**, 83 Goblin cards on 1 Jun. Spells start rotating weekly. | **Fire & Blood**: 16 cards on 19 Jun (Dragon 8, Aztec 8) |
| **S4 "Arcane Cup"** | 1 Jul → 1 Aug | Football-cup theme | **World Cup**: 44 cards (20 on 1 Jul, 24 on 17 Jul; Demon, Nord, Orc, Goblin, Neutral) |
| **S5** | 1 Aug → 1 Sep | Dragons and Goblins | **Iron Wyrm**: 16 Dragon cards on 1 Aug, then 9 Goblin on 14 Aug |
| **S6** | 1 Sep → 1 Oct | — | **Gainsville**: 17 cards on 1 Sep (Ninja, Elf), then 12 on 18 Sep (Gnome, Dwarf, Neutral) |
| **S7** | 1 Oct → 1 Nov | Halloween theme | **Festival Of Frights**: 21 cards on 1 Oct (Pirate, Undead), then 9 on 16 Oct (Orc, Goblin, Demon) |
| **S8 "The Arcanists"** | 1 Nov → 1 Dec | **Second new Dealer: Elyra (Arcanist)**, 100 Arcanist cards on 1 Nov | — |
| **S9 (holiday)** | 1 Dec → (31 Dec) | Holiday theme. Festive versions of Xochi, Mimi, Elyra and Jingle Jack. New Gnome "MegaMod" summon tokens. | **Jingle Bell Brawl**: 22 cards on 1 Dec (Aztec 12, Gnome 10) |

**Player's Choice** is a mixed-faction pack. It holds 18 cards with no release timestamp (base cards) and 12 cards released between May and September. Its own release date is not in the data.

Where each row comes from:

- **Card and pack data:** **[O]** wiki `_He` (`startTime` per card) and `_BS` (pack card lists). Faction counts were computed by us. **[I]**
- **Season 2 theme:** **[O]** [@ArcaneRushh, 16 Apr 2026](https://x.com/ArcaneRushh/status/2044672137454321896)
- **Gauntlet return date:** **[O]** `https://wiki.arcanerush.geargames.com/guide/gauntlet`
- **Fiddle (Goblin):** **[O]** relic rotation `Relic_Seasonal_June` is the first to include SK_4 (Goblin); FAQ "first new Dealer … Season 3 in June"
- **"Arcane Cup" name and 44 cards:** **[C]** Google Play listing snippet (en_AU, "Arcane Cup Season", 44 new cards, 1 Jul 2026), via search. The card count matches the wiki's World Cup pack exactly.
- **Season 5 theme:** **[C]** a community video describes it as "all about Dragons and Goblins".
- **Gainsville:** **[C]** a Google Play (en_IN) snippet advertises limited-edition Gainsville heroes and units.
- **Season 8:** **[O]** The @ArcaneRushh profile shows a "Season 8: The Arcanists" post dated 3 Nov, seen through a search snippet. **[O]** Relic rotation `Relic_Seasonal_Nov` is the first to include SK_17 (Arcanist).
- **Season 9:** **[O]** The @ArcaneRushh profile has posts about 22 new cards (12 Aztec, 10 Gnome) and holiday Dealer versions, seen through a search snippet. **[O]** wiki `M_MD_*` MegaMod tokens are timestamped 1 Dec 2026.
- **Season 9 end:** the 31 Dec date is an assumption from the Dec relic rotation length of 31 days. **[I]**

---

## Full timeline

### 2023: pre-launch

- **2023 (approx.)** The iOS app id `6448436365` belongs to Apple's 2023 id range, which suggests the store listing was created long before the worldwide launch. **[I]** This is an inference only; the App Store page does not show a release date. [App Store](https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365)

### 2024: worldwide mobile launch as "ARCANE RUSH: Battlegrounds"

- **Early Oct 2024: worldwide release on iOS and Android.**
  - Pocket Gamer reported the game "out now" worldwide on 7 Oct 2024. **[P]** [Pocket Gamer, 7 Oct 2024](https://www.pocketgamer.com/arcane-rush-battlegrounds/out-now)
  - Droid Gamers also covered the Android release. **[P]** [Droid Gamers](https://www.droidgamers.com/news/arcane-rush-battlegrounds/) (page returned 403; known from its search listing only)
- **21 Oct 2024: BlueStacks "Launches Worldwide" post**, written with Gear Games' permission. It describes: **[P]** [BlueStacks](https://www.bluestacks.com/blog/news/arcane-rush-global-launch-en.html)
  - 16-player lobbies and 50+ collectible heroes,
  - clans with clan wars and global leaderboards,
  - **seasonal updates every two months**,
  - a **major November update with two new races**.
- **13 Oct 2024: earliest gameplay video in the official wiki's video list.** **[O]** wiki `_Ok`
- **Mid-Nov 2024: new season with Pirates.** **[C]** Videos titled "NEW Season and Pirates?!" (16 Nov 2024) and "Pirates, new heroes, and more!" (28 Nov 2024), from the wiki's video list. **[I]** This is probably one of the two new races BlueStacks announced. The second is unconfirmed.

### 2025: Steam release and the pre-overhaul seasons

- **10 Feb 2025: Steam (PC) release**, app 3039040.
  - Official post: "Arcane Rush has officially arrived on PC". **[O]** [@ArcaneRushh, 10 Feb 2025](https://x.com/ArcaneRushh/status/1888913905520681193)
  - A same-day post links an **Account Sync Guide** for sharing progress between mobile and PC. **[O]** [@ArcaneRushh, 10 Feb 2025](https://x.com/ArcaneRushh/status/1888935956868481126)
  - Release date confirmed by **[C]** [SteamPeaks](https://steampeaks.com/app/3039040/arcane-rush/patches) and [Playtracker](https://playtracker.net/insight/game/111045).
- **13 Feb 2025: first Steam patch note, "Updates for 1.3.10".** **[O]** [Steam news](https://store.steampowered.com/news/app/3039040) (list read through the Steam Web API `ISteamNews/GetNewsForApp`)
- **Late Feb 2025: Nord faction cards arrive.** **[C]** Videos titled "Je Test la Nouvelle Tribu" (24 Feb) and "The NEW Nord Cards are INCREDIBLE" (26 Feb), from the wiki video list.
- **28 Feb 2025: Season 4 card reveals.** Gnome cards **Buddy Botsitter** and **Junkyard Guru** were revealed, with Junkyard Guru the last card before the "countdown to Season 4". **[O]**
  - [@ArcaneRushh, 28 Feb 2025 (Buddy Botsitter)](https://x.com/ArcaneRushh/status/1895319275755446724)
  - [@ArcaneRushh, 28 Feb 2025 (Junkyard Guru)](https://x.com/ArcaneRushh/status/1895428751762100400)
- **Early Mar 2025: pre-overhaul Season 4 starts.** **[C]** A video titled "Nouvelle Saison sur ARCANE RUSH", 4 Mar 2025.
- **Spring 2025: weekly Steam patches.** Builds v1.4.0 (25 Feb) to v1.5.1 (29 Apr) all carry only the generic note "performance optimizations and bug fixes". **[O]** [Steam news](https://store.steampowered.com/news/app/3039040)
- **30 Apr 2025: Season 5 teaser** featuring the card **Kharon the Psychopomp**. **[O]** [@ArcaneRushh, 30 Apr 2025](https://x.com/ArcaneRushh/status/1917514278539780168)
  - Community videos tagged "Season 5" run from May to June 2025. **[C]**
- **Mid-2025: the original Gauntlet mode launches.** **[P]** [PC Gamer (sponsored, undated)](https://www.pcgamer.com/games/speedy-card-battler-arcane-rush-has-just-launched-a-new-gauntlet-mode)
  - The feature describes 1-vs-1 ladder matches against about 50 similarly ranked players and weekly clan chests.
  - It also says a new season arrives every two months.
  - **[C]** The first Gauntlet video in the wiki list is dated 18 Jun 2025.
- **23 Jun 2025: Season 6 "Way of the Shadow" card-reveal path** begins with the Ninja **Shade**. **[O]** [@ArcaneRushh, 23 Jun 2025](https://x.com/ArcaneRushh/status/1937088241053708649)
  - **Early Jul 2025: Season 6 goes live** with the new Dealer **Saya** and the Ninja faction. **[C]** Videos "New Dealer Saya … ARCANE RUSH SEASON 6" and "NEW Season, Ninjas are Here!", both 2 Jul 2025.
- **19 Jun to 28 Aug 2025: weekly Steam builds** v1.6.0 to **v1.7.1**. v1.7.1 (28 Aug 2025) is the **last** patch note posted to Steam news; later Steam builds were pushed without notes. **[O]** [Steam news](https://store.steampowered.com/news/app/3039040); **[C]** [SteamPeaks](https://steampeaks.com/app/3039040/arcane-rush/patches)
- **24 Aug 2025: scheduled server maintenance**, announced 18 Aug. **[O]** [@ArcaneRushh, 18 Aug 2025](https://x.com/ArcaneRushh/status/1957261168659308662)
- **Sep 2025: pre-overhaul Season 7.** **[C]** Videos tagged "ARCANE RUSH SEASON 7", 8 to 18 Sep 2025.
- **Nov 2025: pre-overhaul Season 8.** No official source found. **[I]** This is inferred only from the two-month cadence.
- **Late 2025: Gear Games raises $5M** in non-dilutive funding from **Metica**, which also provides user-acquisition and monetisation support. **[P]** [NextBigGames, 25 Dec 2025](https://nextbiggames.com/2025/12/25/gear-games-raises-5m-to-scale-card-battler-arcane-rush-with-metica-support/); [PocketGamer.biz](https://www.pocketgamer.biz/gear-games-secures-5m-to-scale-its-new-card-battler-arcane-rush/)

### 2026: the overhaul and monthly seasons

- **Jan 2026: pre-overhaul Season 9, Dealer Barmund.** **[C]** Barmund gameplay videos from 13 Jan 2026 in the wiki list, and a YouTube description calling Barmund the "Season 9 dealer".
- **Early Mar 2026: pre-overhaul Season 10** introduces **Jingle Jack** as the newest Dealer. **[O]** @ArcaneRushh post dated 3 Mar, seen through a search snippet: [profile](https://x.com/ArcaneRushh). In the overhaul he became the permanent **Neutral** Dealer.
- **7 Apr 2026: v1.10.6.** A download mirror lists version 1.10.6 with this date. **[C]** [soft112](https://arcane-rush-battlegrounds.soft112.com/)
  - **[I]** This is probably the last 1.x build. App Store version history shows 2.x builds by June 2026, so the overhaul probably shipped as **2.0**. A community video also uses the phrase "Arcane Rush 2.0".
- **28 Mar 2026: Season 1 data begins.** The wiki's first seasonal relic and spell rotation (`Relic_Seasonal_1`, `Spell_Seasonal_1`, named "april") starts here. **[O]** wiki `_K4`/`_D4`
- **13 Apr 2026: "Season 1: NEW BEGINNING", the overhaul announcement.** **[O]** [@ArcaneRushh, 13 Apr 2026](https://x.com/ArcaneRushh/status/2043556704516989115)
  - Headline features: faction-focused Dealers, a custom squad of any 8 Dealers, PvE dungeons and a new card system.
  - Compensation paid in four weekly installments.
  - Spells and relics no longer owned.
  - Gauntlet removed until Season 2.
  - Clan Donations removed.
  - Seasons now monthly.
  - **[O]** [Overhaul FAQ](https://wiki.arcanerush.geargames.com/guide/overhaul-faq)
  - The exact patch day between 28 Mar and 13 Apr is not confirmed.
- **16 Apr 2026: Season 2 "BAEWATCH" teased**, with summer Dealer outfits and the first Premium Pack built around **Tuck & Barmund**. **[O]** [@ArcaneRushh, 16 Apr 2026](https://x.com/ArcaneRushh/status/2044672137454321896)
- **28 Apr 2026: Google Play listing updated** with text about the overhaul. **[C]** Play listing snippet via search.
- **1 May 2026: Season 2 starts.** **[O]** wiki rotations
  - The Baewatch pack's first 16 cards go live, and 9 more follow on 15 May.
  - Gauntlet is due back; the official Gauntlet page says "Coming May 1st, 2026".
- **1 Jun 2026: Season 3. First post-overhaul new Dealer, Fiddle (Goblin).**
  - 83 Goblin cards are timestamped 1 Jun.
  - The Goblin Dealer joins the relic rotation.
  - From this month the **spell pool rotates weekly**, in four sub-rotations per month (`June_w1`…`w4`, 18 spells each).
  - **[O]** wiki `_He`, `_K4`, `_D4`
- **19 Jun 2026: Fire & Blood event pack**: Dragon and Aztec, 16 cards. **[O]** wiki `_BS`/`_He`
- **24 Jun 2026: App Store v2.3.2.** This is the oldest entry in the visible App Store version history. From here the history shows **weekly 2.x releases** up to **v2.8.2** in late Nov 2026, all with the note "Performance optimizations and bug fixes". **[O]** [App Store version history](https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365)
- **1 Jul 2026: Season 4, "Arcane Cup".** **[C]** Play listing snippet; **[O]** wiki
  - The World Cup pack's first 20 cards go live, then 24 more on 17 Jul, for 44 in total.
  - The 1 Jul drop is 9 Orc, 10 Goblin and 1 Neutral cards. The 17 Jul drop adds 15 Demon and 9 Nord.
- **1 Aug 2026: Season 5, Iron Wyrm pack.** 16 Dragon cards, then 9 Goblin cards on 14 Aug. **[O]** wiki
- **24 Aug 2026 (date unverified): pinned roadmap post** listing Dealer Skins, Dungeons, Co-op PvE and an updated Pity System. **[O]** seen through a search snippet: [@ArcaneRushh](https://x.com/ArcaneRushh)
- **1 Sep 2026: Season 6, Gainsville pack.** 17 cards (Ninja, Elf), then 12 on 18 Sep (Gnome, Dwarf, Neutral). **[O]** wiki
- **1 Oct 2026: Season 7, Festival Of Frights pack.** 21 cards (Pirate, Undead), then 9 on 16 Oct (Orc, Goblin, Demon). **[O]** wiki
- **15 Oct to 27 Nov 2026: weekly Steam builds with no patch notes.** The latest is build 26941907 on 27 Nov 2026. **[C]** [SteamPeaks](https://steampeaks.com/app/3039040/arcane-rush/patches)
- **1 Nov 2026: Season 8 "The Arcanists". Second post-overhaul new Dealer, Elyra (Arcanist).**
  - 100 Arcanist cards are timestamped 1 Nov.
  - The Arcanist Dealer joins the relic rotation, which now has 13 relic Dealers.
  - Official post dated 3 Nov (search snippet).
  - **[O]** wiki; [@ArcaneRushh](https://x.com/ArcaneRushh)
- **30 Nov 2026: balance update.** Changes to Arcanist, Demon, Ninja, Aztec, Dragon and Undead. **[O]** @ArcaneRushh, seen through a search snippet. Individual changes have not been collected yet.
- **1 Dec 2026: Season 9 (holiday).** **[O]** wiki `_BS`, `M_MD_*`; @ArcaneRushh (search snippets)
  - The **Jingle Bell Brawl** pack brings 22 cards: 12 Aztec and 10 Gnome.
  - Nine Gnome **MegaMod** summon tokens arrive: Grabber, Power-Gauntlet, Clawbot, Thruster, Wham-Bam, Arc-Saw, Raygun, Stomp-Boot and Cryo-Core.
  - Festive versions of Xochi, Mimi, Elyra and Jingle Jack.
  - The wiki's internal clock is set to 1 Dec 2026 17:00 UTC, and it shows patch **2.8.2**. **[O]** wiki bundle constant
- **Dec 2026: next spell rotation scheduled.** The data already contains `Spell_Seasonal_Dec_w1` (1 to 11 Dec). Later December weeks are not in the snapshot. **[O]** wiki `_D4`

---

## Dealer arrival order

| Dealer (faction) | Pre-overhaul (character-Dealer era) | After the overhaul |
|---|---|---|
| Fiddle | Early (2024) Dealer. A Steam forum post says "Fiddle from season one". **[C]** | Goblin Dealer, added **1 Jun 2026 (S3)**. **[O]** |
| Tuck | "Season two" per the same Steam post **[C]**. Pirate videos from Nov 2024 **[C]**. | Pirate. Baewatch Premium Pack (S2). **[O]** |
| Gorm | "Last dealer came with Season 3" per the Steam post **[C]**. Feb 2025 videos **[C]**. | Nord **[O]** |
| Mimi | Featured Mar–Apr 2025 (pre-overhaul S4) **[C]** | Gnome **[O]** |
| Mortimer | Featured May–Jun 2025 (pre-overhaul S5) **[C]** | Undead **[O]** |
| Saya | **New Dealer in pre-overhaul Season 6, Jul 2025** **[C]** (Ninja reveal **[O]** 23 Jun 2025) | Ninja **[O]** |
| Thunk | Featured Sep 2025 (pre-overhaul S7) **[C]** | Orc **[O]** |
| Barmund | Pre-overhaul S9, Jan 2026 **[C]** | Dwarf. Baewatch Premium Pack (S2). **[O]** |
| Jingle Jack | Pre-overhaul S10, Mar 2026 **[O]** (search snippet) | **Neutral**, always in the lineup **[O]** |
| Roni, Brimlet, Gulfang, Xochi | No dated source found | Elf, Demon, Dragon, Aztec. All present from Season 1 (2026). **[O]** |
| Elyra | — | Arcanist, added **1 Nov 2026 (S8)** **[O]** |

Sources for the pre-overhaul column:

- **[C]** [Steam discussion "Fiddle, Gorm, Tuck"](https://steamcommunity.com/app/3039040/discussions/0/600770866798678608/), seen through a search snippet. The page could not be fetched.
- **[C]** Video dates from the official wiki's video list (`_Ok`). The list labels each video with a Dealer and a faction, and we take that label as the Dealer featured at the time. **[I]**

---

## Steam patch-note log (2025)

All entries carry only the generic note "performance optimizations and bug fixes". **[O]** [Steam news for app 3039040](https://store.steampowered.com/news/app/3039040)

| Date | Version | Date | Version |
|---|---|---|---|
| 13 Feb | 1.3.10 | 9 May | 1.5.3 |
| 20 Feb | 1.3.11 | 15 May | 1.5.4 |
| 25 Feb | 1.4.0 | 22 May | 1.5.5 |
| 27 Feb | 1.4.1 | 29 May | 1.5.6 |
| 6 Mar | 1.4.2 | 5 Jun | 1.5.7 |
| 13 Mar | 1.4.3 | 12 Jun | 1.5.8 |
| 27 Mar | 1.4.5 | 19 Jun | 1.6.0 |
| 3 Apr | 1.4.6 | 27 Jun | 1.6.1 |
| 10 Apr | 1.4.7 | 4 Jul | 1.6.2 |
| 12 Apr | 1.4.8 | 10 Jul | 1.6.3 |
| 17 Apr | 1.4.9 | 17 Jul | 1.6.4 |
| 19 Apr | 1.4.10 | 24 Jul | 1.6.5 |
| 25 Apr | 1.5.0 | 31 Jul | 1.6.6 |
| 29 Apr | 1.5.1 | 7 Aug | 1.6.8 |
| 8 May | 1.5.2 | 14 / 21 / 28 Aug | 1.6.9 / 1.7.0 / 1.7.1 |

## Gaps to close

- **Overhaul patch date.** Somewhere between 28 Mar 2026 (data) and 13 Apr 2026 (announcement).
- **Pre-overhaul Seasons 1–3 and 8.** No official dates or contents found.
- **Unnamed 2026 seasons.** No official names found for S3, S5, S6, S7 and S9.
- **Google Play "Major update" events.** The event pages for ids `4828286012753174793` and `4831169252015901909` returned 404 to our fetcher; only their title "Major update" is known from search listings. Check them again from a browser.
- **Steam store page and announcement hub.** Both could not be fetched from our environment. Store tags such as cross-platform multiplayer and Steam Deck status are therefore unverified.

## Sources

- Official wiki snapshot (`tools/.cache/wiki_raw/*_He|_BS|_K4|_D4|_Ok|_cC.json`, `tools/.cache/wiki_bundle.js`):
  - https://wiki.arcanerush.geargames.com/
  - https://wiki.arcanerush.geargames.com/guide/overhaul-faq
  - https://wiki.arcanerush.geargames.com/guide/gauntlet
- Official X posts:
  - https://x.com/ArcaneRushh/status/1888913905520681193
  - https://x.com/ArcaneRushh/status/1888935956868481126
  - https://x.com/ArcaneRushh/status/1895319275755446724
  - https://x.com/ArcaneRushh/status/1895428751762100400
  - https://x.com/ArcaneRushh/status/1917514278539780168
  - https://x.com/ArcaneRushh/status/1937088241053708649
  - https://x.com/ArcaneRushh/status/1957261168659308662
  - https://x.com/ArcaneRushh/status/2043556704516989115
  - https://x.com/ArcaneRushh/status/2044672137454321896
  - https://x.com/ArcaneRushh
- Steam:
  - https://store.steampowered.com/news/app/3039040
  - https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3039040
  - https://store.steampowered.com/app/3039040/Arcane_Rush/
- Stores:
  - https://apps.apple.com/us/app/arcane-rush-auto-battler/id6448436365
  - https://play.google.com/store/apps/details?id=com.alleylabs.battlegrounds
  - https://play.google.com/store/apps/eventdetails/4828286012753174793
  - https://play.google.com/store/apps/eventdetails/4831169252015901909
- Press:
  - https://www.pocketgamer.com/arcane-rush-battlegrounds/out-now
  - https://www.bluestacks.com/blog/news/arcane-rush-global-launch-en.html
  - https://www.droidgamers.com/news/arcane-rush-battlegrounds/
  - https://www.pcgamer.com/games/speedy-card-battler-arcane-rush-has-just-launched-a-new-gauntlet-mode
  - https://nextbiggames.com/2025/12/25/gear-games-raises-5m-to-scale-card-battler-arcane-rush-with-metica-support/
  - https://www.pocketgamer.biz/gear-games-secures-5m-to-scale-its-new-card-battler-arcane-rush/
- Community / aggregators:
  - https://steampeaks.com/app/3039040/arcane-rush/patches
  - https://playtracker.net/insight/game/111045
  - https://arcane-rush-battlegrounds.soft112.com/
  - https://steamcommunity.com/app/3039040/discussions/0/600770866798678608/
  - https://arcanerushed.app/
  - https://www.youtube.com/watch?v=SQX3-T6i4FY
