---
title: Brimlet — Demon guide
summary: How Brimlet's Demons turn discarded cards into board-wide stats, which units and heroes carry each discard line, and how to pilot them from Tier 1 to the Final Stage.
order: 8
---

[[dealer:brimlet]] is the Demon dealer (official id `SK_5`). His pool has 117 cards spread over 20 unit slots: 3 at Tier 1, 4 each at Tiers 2–4, and 5 at Tier 5. He also has 40 heroes and one token, the Graham, which several Hollowed cards create. This page goes through the whole kit. Card text and stats come from the official wiki. Effect text and tiers come from the community planner at arcanerushed.app, and community grades are marked as opinion.

**Data note:** card text here was checked against the data of 1 January 2027 (Season 10). The official 30 Nov 2026 balance update changed Demon cards without a list of changes we could collect, so Demon card pages still carry a "Check in game" note ([Unknowns](/guides/unknowns)). Community grades are still votes from before Season 10.

## Identity & how this faction wins

Brimlet wins by **throwing cards away**. Most Demons either discard a card from your hand or pay you when they are discarded. Each discard can:

- buff your board or your hand,
- count toward a "discarded this game" total that late Demons scale from,
- hand you back an exact copy of the discarded card, so you can discard it again next turn.

The core loop:

1. **Enablers** discard a unit from your hand. They fire on Play (e.g. [[unit:Dropout Demonologist]]), on End Turn (e.g. [[unit:Stingy Imp Poster]]) or during combat (e.g. [[unit:MVP Lucifair]]).
2. **Discarded cards** pay out and usually return to your hand. [[unit:Loyal Chainbreaker]] gives your units +2/+2 and returns a copy. [[unit:Hardented Wrath]] gives 2 Demons +6/+6 permanently and returns an exact copy.
3. **Payoffs** scale with the number of discards. [[unit:Mild Gorgon Zola]] gives your units +6/+6 every time a unit is discarded. [[unit:Cleaving Cerberus]] has +2/+2 for every unit you discarded this game.

Two official rules decide how this plays:

- **A discard needs a card in hand.** The official Discarded keyword page says a discard ability does nothing if your hand is empty. Keep spare cards in hand, ideally ones that pay out when discarded.
- **Your hand holds 6 cards.** Any card you receive while the hand is full is destroyed. Brimlet hands you a lot of copies and Demons, so leave room.

Community view (arcanerushed, summarised in our words): the plan is a repeating cycle. Discards pump your Demons, [[unit:Balrock the Fallen]] trades leftover cards for Tier 4–5 Demons, and every pass through the loop leaves a stronger board.

## Core keywords

| Keyword | Official meaning | Why Brimlet cares |
|---|---|---|
| [[kw:Discarded]] | Triggers when this card is discarded from your hand | The payout half of every discard. 32 Brimlet cards carry it, more than any other keyword in his pool |
| [[kw:Fading]] | Discarded automatically if still in your hand at end of turn | A free discard with no enabler: [[unit:Crawler]], [[unit:Compounding Devilkin]], [[unit:Doubling Chainbreaker]] |
| [[kw:Play]] | Triggers when played from hand | Most shop-phase discard enablers ([[unit:Generous Invoker]], [[unit:Hellspawn Vanguard]]) |
| [[kw:End Turn]] | Triggers at end of your turn | Repeating discard engines: [[unit:Balrock the Fallen]], [[unit:Greedy Imp Poster]], [[unit:Expressive Imp Poster]] |
| [[kw:Ongoing]] | Active while on the board | Discard counters and auras: [[unit:Mild Gorgon Zola]], [[unit:Master Doomsayer]], [[unit:Chain Reaction Hellspawn]] |
| [[kw:Kickstart]] | Triggers at the start of combat | Cashes in your discard count ([[unit:Fragrant Gorgon Zola]]) or discards in combat ([[unit:MVP Lucifair]]) |
| [[kw:Death]] / [[kw:Avenge (X)]] | On death / after X allies die | Combat discards: [[unit:Maestro Soulflame]], [[unit:Web-Hands Doomsayer]], [[unit:Super Sub Hollowed]] |

**Terms that matter.** These definitions are from the official beginner guide:

- **Stats gained in combat are temporary** unless the card says "permanently".
- **"This game"** counts everything that happened since the start of the run.
- **A plain copy** is a non-golden base card. **An exact copy** keeps everything, including buffs.

So [[unit:Hardented Wrath]] returning an *exact* copy keeps its own buffs, while a *plain* copy starts fresh.

## Key units by tier

Each table picks out the standout versions, so one slot can appear twice and others not at all. Stats are the official base stats of that exact version (versions in one slot can differ, e.g. Crawler 0/1 vs Jumpscare Crawler 3/2); golden doubles them. "CT" is the community tier from arcanerushed, an opinion and not an official grade.

### Tier 1

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Compounding Devilkin]] | 3/2 | C | Fading. When discarded, its sell value rises by 1 (up to 6) and you get an exact copy back. It turns early discards into income |
| [[unit:Undecided Devilkin]] | 3/2 | D | 1 Coin next turn when played or discarded. A cheap way to fund discards |
| [[unit:Airborne Crawler]] | 0/1 | B | Fading. When discarded, summons a random Demon, or gives you one if the board is full. Free Demon generation |
| [[unit:Jumpscare Crawler]] | 3/2 | B | Fading. When discarded, summons itself next combat and returns a copy, so it is a repeatable extra body |
| [[unit:Auric Mimic]] | 2/3 | C | Gains +2/+2 permanently plus Barrier until next turn whenever you add a Demon. Brimlet adds Demons constantly |

### Tier 2

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Boundless Hellspawn]] | 3/4 | A | When discarded, gives Demons everywhere +4/+4 and permanently improves its own bonus by +2/+2. Its "Start Turn: Return me to your hand" clause makes it a discard you can repeat |
| [[unit:Bird-Scarer Hellspawn]] | 3/4 | B | Grows by +2/+2 each discard and returns an exact copy. Festival Of Frights pack |
| [[unit:Expressive Imp Poster]] | 4/3 | B | End Turn: discard a unit to give your units +2/+2. Discards every turn with no extra cards needed |
| [[unit:Greedy Imp Poster]] | 4/3 | C | End Turn: discard a unit, then gain +2/+2 for each card in your hand. A hand-size payoff |
| [[unit:Eternal Invoker]] | 3/3 | C | Play: discard a unit to get a Demon (1 use), and it returns to your hand at Start Turn. A discard you can replay every turn, assuming the use resets when it returns (the card doesn't say) |
| [[unit:Versatile Hollowed]] | 2/4 | B | Play: get a Graham for each different faction on your board. Strong in mixed boards |

### Tier 3

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Ankle-Breaker Bullish]] | 4/4 | **S** | If discarded **in combat**, gives your units +10/+10, summons itself and returns an exact copy. The centrepiece of the combat-discard line (World Cup pack) |
| [[unit:Tourney Host Hell Bloom]] | 4/3 | A | On Attack, discards 2 units, gains the stats of the strongest and summons a Demon. A combat discard enabler |
| [[unit:Late-Registered Demonologist]] | 4/5 | C | Play: discard a unit to get a Demon and give allies +3/+3. A solid all-round enabler |
| [[unit:Audacious Gargoyle]] / [[unit:Gargoyle Reanimator]] | 6/2 | B | Re-summon the highest-DMG unit you discarded this game, on Death or Avenge(2). Your discards come back in combat |
| [[unit:Bullish Phenom]] | 4/4 | C | When discarded, gains +3/+3 and returns an exact copy, so it grows every cycle |

### Tier 4

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Cleaving Cerberus]] | 4/4 | A | Cleave, and +2/+2 for every unit discarded this game. Its Death passes Cleave to a Demon |
| [[unit:Triple-Threat Cerberus]] | 4/4 | A | Whenever a Demon takes damage, it gains +2 DMG permanently per Demon discarded this game |
| [[unit:Master Doomsayer]] | 2/4 | A | Your first discard each turn gets you a Demon with a Discarded ability. It feeds the loop |
| [[unit:Web-Hands Doomsayer]] | 2/4 | A | Avenge(3): Demons everywhere +5/+5, then discard your hand. A mid-combat discard trigger |
| [[unit:Box-to-Box Hellspawn]] | 6/4 | A | End Turn: Demons in hand gain +3/+3 for each unit discarded last combat. The hand-buff bridge |
| [[unit:Trivela Chainbreaker]] | 6/5 | B | Grows +4/+4 in hand whenever a Demon is played or discarded, and returns an exact copy when discarded |
| [[unit:Hellspawn Bounder]] | 6/4 | C | Play: discard your hand to give your units +3/+3 for each Demon on board. A burst turn |

### Tier 5

| Unit | Stats | CT | Why it matters |
|---|---|---|---|
| [[unit:Balrock the Fallen]] | 5/8 | **S** | End Turn: discard 3 units to get a Tier 4–5 Demon. The golden version gets a Demon of your Shop Tier instead. The engine that upgrades your junk |
| [[unit:Mild Gorgon Zola]] | 9/6 | **S** | Your units get +6/+6 every time a unit is discarded. The biggest shop-phase payoff |
| [[unit:Fangirl Gorgon Zola]] | 9/6 | **S** | Barrier. On Attack, summons the highest-DMG Demon from your hand to attack first. The hand-buff finisher |
| [[unit:Fragrant Gorgon Zola]] | 9/6 | A | Kickstart: your Demons get +4/+4 for each unit discarded this game |
| [[unit:Soulkeeper Balrock]] | 5/8 | A | Play: discard your hand, then your Demons in hand and on board get +2/+2 per card discarded |
| [[unit:Hardented Wrath]] / [[unit:Eternal Wrath]] | 5/5 | A | Discard payoffs for Demons. Hardented gives 2 Demons +6/+6 permanently and returns an exact copy; Eternal gives your Demons Cleave and +4/+4 and improves its own bonus instead of returning a copy |
| [[unit:Starboy Wrath]] | 5/5 | A | If discarded in combat, gives its stats to a random Demon ally, and you get an exact copy back |
| [[unit:Maestro Soulflame]] | 11/6 | A | Taunt. Death: your hand gets +4/+4 (improving by +2/+1 each time), then is discarded. This fires every combat-discard payoff at once |
| [[unit:MVP Lucifair]] | 7/4 | A | Kickstart: discard your whole hand and gain its stats. A combat discard plus a huge attacker |

Golden versions double the numbers, with a few changes worth knowing. [[unit:Balrock the Fallen]] golden fetches a Demon of your Shop Tier instead of Tier 4–5. [[unit:Demonologist Cheerleader]] golden discards your whole hand.

## Engines & build lines

arcanerushed names three Brimlet play styles. The card lists below come from its dealer page; the commentary is our own analysis.

### 1. Shop Discard (stats in the Recruit phase)

Discard during your turn so the stats are **permanent**.

- **Payoffs:** [[unit:Mild Gorgon Zola]], [[unit:Chain Reaction Hellspawn]], [[unit:Altruistic Chainbreaker]], [[unit:Hardented Wrath]], [[unit:Triple-Threat Cerberus]].
- **Enablers:** [[unit:Expressive Imp Poster]], [[unit:Soulflame Orchestrator]] (triggers a Demon's Play ability every few discards), [[unit:Boundless Hellspawn]].
- **How it plays:** each End Turn, Expressive Imp Poster discards a card that returns itself, such as a Chainbreaker or Wrath. With Mild Gorgon Zola on board, every one of those discards adds +6/+6 to your units.

### 2. Combat Discard (stats during the fight)

Discard while combat is running so that the "if discarded in combat" cards go off.

- **Payoffs:** [[unit:Ankle-Breaker Bullish]], [[unit:Starboy Wrath]], [[unit:Benchwarmer Wrath]].
- **Enablers:** [[unit:MVP Lucifair]] (Kickstart), [[unit:Tourney Host Hell Bloom]] (Attack), [[unit:Web-Hands Doomsayer]] (Avenge), [[unit:Maestro Soulflame]] and [[unit:Diving Header Soulflame]] (Death).
- **Scalers:** [[unit:Fragrant Gorgon Zola]] and [[unit:Audacious Gargoyle]].
- **Hero support:** [[hero:Tormin Icegaze]], whose Kickstart discards a random unit from your hand, and [[hero:Paladin Ulrich]], whose 0-gold active discards a random unit (both community B).
- **Watch out:** official rules make combat stat gains temporary. Ankle-Breaker's +10/+10 lasts only for that fight. What carries over to the next turn are the exact copies and anything marked "permanently".

### 3. Hand Buff (grow the cards you're holding)

Buff the Demons in your hand, then dump them onto the board or into a payoff.

- **Hand growers:** [[unit:Box-to-Box Hellspawn]], [[unit:Trivela Chainbreaker]], [[unit:Comrade Mimic]], [[unit:Midfield Destroyer Balrock]], [[unit:Soulkeeper Balrock]].
- **Cash-out:** [[unit:Fangirl Gorgon Zola]] pulls your strongest hand Demon into combat. [[unit:MVP Lucifair]] absorbs your whole hand. [[unit:Maestro Soulflame]] buffs the hand and discards it.
- **Heroes:** [[hero:Admiral Riptide]] (End Turn: +1/+1 to your units per unit in hand) and [[hero:Mugbit]].

### 4. Balrock conversion (the late-game top-up)

Any line can end here. [[unit:Balrock the Fallen]] turns 3 low-value cards into a Tier 4–5 Demon each End Turn. [[unit:Balrock]] (Rare) swaps non-Demons in your hand for Demons. That makes it the glue when your other two factions keep sending you off-faction cards.

## Best heroes

Ranked by the arcanerushed community tier and score, with our notes on fit. Heroes are dealer-locked, so these are offered only when Brimlet is one of your 3 active factions.

| # | Hero | Rarity | CT | Ability (official) | Why |
|---|---|---|---|---|---|
| 1 | [[hero:Gunhild The Seer]] | Epic | A | The first time you ever sell a given unit, you get a plain copy back (once per turn) | Selling becomes nearly free, and the copy counts toward a triple |
| 2 | [[hero:Baron Thraal]] | Epic | A | After you play 3 units, your next Shop upgrade costs 3 less | Gets you to Balrock and Gorgon Zola faster. Brimlet plays many cards per turn |
| 3 | [[hero:Mistress Erzsebet]] | Epic | A | Your first Refresh each turn is free and shows only units of your current Shop Tier | Free digging every turn for your Tier 5 payoffs |
| 4 | [[hero:Felicia Evergreen]] | Legendary | B | Avenge(4): all allies get Revive (once) | Your pumped board fights twice in the fight that matters |
| 5 | [[hero:Dreadlord Azrath]] | Epic | B | Kickstart: non-Neutral front-row units on **both** sides get Revive | Keeps your front Demon alive, but helps the enemy front row too |
| 6 | [[hero:Madame Moira]] | Epic | B | After 3 turns, get a golden Neutral | A delayed but free golden unit |
| — | [[hero:Admiral Riptide]] | Rare | B | End Turn: units +1/+1 per unit in hand | Best fit for Hand Buff |
| — | [[hero:Tormin Icegaze]] | Epic | B | Kickstart: discard a random unit in hand, get a same-faction unit next turn | A free combat discard each fight, which suits Combat Discard |
| — | [[hero:Paladin Ulrich]] | Rare | B | Active, 0 gold: discard a random unit to get a random unit of the same tier | An on-demand discard that triggers your Discarded cards |

Avoid the D-grade actives, such as [[hero:Belzebob]] and [[hero:Armando Magnus]]: they cost gold for little return. [[hero:Wamphisto]] has no community grade yet.

## Relics worth taking

Relics are no longer owned or upgraded. The official Overhaul FAQ says they rotate each season. Each month every faction dealer offers 4 relics at Epic level. In Brimlet's rotations so far there has been exactly one relic per shop tier (2–5), and you choose one each time you upgrade into that tier.

**January 2027 (Season 10, current rotation, 1 January to 1 February):**

| Tier | Relic | Effect (official, Epic) | Verdict |
|---|---|---|---|
| 2 | [[relic:Sinister Charm]] | Get 2 Coin Spells and give two allies +2/+2 | Early coins and a little tempo. The spells take hand slots until you cast them |
| 3 | [[relic:Infernal Codex#Relic_SK_5_3]] | When any card is added to your hand by an ability, give your units +3/+3 (2 uses) | Brimlet triggers it almost at once, so take it with a full board for +6/+6 each |
| 4 | [[relic:Voidcaller’s Sigil]] | After you discard 4 units, get 6 Coins at the start of your next turn (1 use) | 4 discards fit in one or two turns with Fading cards and [[unit:Expressive Imp Poster]]. 6 Coins speeds up Tier 5 |
| 5 | [[relic:Archdemon's Ruby]] | After 1 turn, Discover a Tier 4–5 unit (3 uses) | The best of the set in our view: three looks for [[unit:Mild Gorgon Zola]] or [[unit:Balrock the Fallen]] |

Our view: this is a good month for the discard plan, because three of the four relics reward what Brimlet already does or digs for its payoffs.

**Name collision:** two different relics are both named "Devil's Gauntlet". The T5 relic from December's rotation is `Relic_S6_53`. Neither is offered in January. Brimlet's signature relic `Relic_SK_5_2` (rotated in October) reads "Start Turn: Discard the strongest unit in your hand to give its stats to a random ally" (2 uses), which is a free discard. "All-Seer's Codex" is likewise shared: the signature version (August) makes your front-left unit attack immediately at Kickstart and gives it Flying if it's a Demon. [[relic:Infernal Codex#Relic_SK_5_3]] is the signature version too; an older relic of that name counts only units.

**Strong relics from earlier rotations.** These may return in a future rotation:

- [[relic:Book of Doom]] (T4; June, December): when you play a unit, give units of its faction everywhere stats equal to its Tier (3 uses). Best in a Demon-heavy run.
- [[relic:Minion Spawner]] (T3; Season 1, September, December): Start Turn, get a Tier 2–3 unit from your most common faction (3 uses).
- [[relic:Fiendish Soulstone]] (T4; May, July, October): a spell that gives 2 Coins and a copy of the last unit you discarded.
- [[relic:Abyssal Edge]] (T5; September): a spell that gives 3 random Demons, each with +2/+2 per unit discarded this game.
- [[relic:Mystical Vial]] (T2; Season 1, August, November): after each unit you play, its faction gets +2/+2 everywhere (3 uses).

## Spells

Brimlet has no Demon-specific spells. **Dealer Spells** are an official shared pool of 18 that every player draws from, used only in **Clan War and Gauntlet**, and the official keyword page says the pool changes each season (the rotation data shows weekly changes since June 2026). The January 2027 week 1 pool includes [[spell:Triggered Demise]] ("Trigger an ally's Death ability."), which on [[unit:Maestro Soulflame]] discards your whole hand in the shop. December 2026 offered Legendary spells that are not in that pool: [[spell:Golden Scarab]], [[spell:Jingle-Go-Round]], [[spell:Anvil of Fates]] and [[spell:Unyielding Helmet]]. Their text, transcribed from the official card art: Golden Scarab "Choose a unit. Double its stats.", Jingle-Go-Round "The first (1) unit you summon each combat gains DMG equal to your strongest unit.", Anvil of Fates "The next time you would lose a heart, prevent it and make a random ally Golden next turn." and Unyielding Helmet "Start Turn: Gain Coins equal to your Shop Tier." The full list is on the [Spells](/spells) page.

In normal runs, Brimlet's "spells" are relic-generated: Coin Spells from [[relic:Sinister Charm]] (offered in January) and [[relic:Abyssal Fang]], plus the spells from Fiendish Soulstone and Abyssal Edge. Spells take hand slots too. Keep that in mind: most enablers say "discard a unit", so a hand full of spells leaves them nothing to discard.

## Positioning

The official rules set the attack order from slot 1 (top-left) to slot 6 (bottom-right). Kickstart and End Turn abilities trigger in the same order. A back-row unit is protected by the unit directly in front of it (column shielding).

- **Front row:** a durable Demon. [[unit:Maestro Soulflame]] (11/6, Taunt) is ideal, because it pulls attacks onto itself and its Death discards your hand at a useful time. [[unit:Auric Mimic]] gains Barrier whenever you add a Demon.
- **Slot 1 for attack triggers:** [[unit:Fangirl Gorgon Zola]] and [[unit:Tourney Host Hell Bloom]] act when they attack. Slot 1 swings first, so their summons and discards happen before the enemy has hit much.
- **Back row:** keep your scalers safe: [[unit:Mild Gorgon Zola]], [[unit:Balrock the Fallen]], [[unit:Triple-Threat Cerberus]]. arcanerushed specifically recommends protecting Balrock.
- **Slot order for Kickstart:** [[unit:MVP Lucifair]] discards your hand at Kickstart. Put it **before** any Kickstart unit that wants the discard count already raised, such as [[unit:Fragrant Gorgon Zola]], which counts discards this game.
- **Adjacency cards:** [[unit:Unbothered Soulflame]] uses "the Demon to my left", [[unit:Soulflame Manipulator]] "the Demon to my right", and [[unit:Doppelganger Lucifair]] "the enemy opposite of me". Place them on purpose.
- **Go wide:** the side with more units attacks first. Death and Avenge summons ([[unit:Audacious Gargoyle]], [[unit:Ankle-Breaker Bullish]]) need free space. arcanerushed records (on its Gulfang page) that a summon fails when there is no empty slot.

## Game plan

**Early (Tiers 1–2).**

- Buy Devilkins and Crawlers for income and free discards. Buy [[unit:Auric Mimic]] if you see it.
- Pick up one repeatable discard target, such as [[unit:Boundless Hellspawn]] or another Hellspawn that returns a copy.
- Add one End Turn enabler ([[unit:Expressive Imp Poster]] or [[unit:Stingy Imp Poster]]).
- Don't over-invest in Tier 1 stats.

**Mid (Tiers 3–4).**

- Lock in your line. [[unit:Master Doomsayer]] or [[unit:Late-Registered Demonologist]] keeps cards flowing.
- Pick one scaler: [[unit:Cleaving Cerberus]] for any line, Ankle-Breaker for combat discard, Box-to-Box for hand buff.
- Every discard now raises your "this game" counters, so a cheap discard is never wasted.

**Late (Tier 5).**

- Find [[unit:Mild Gorgon Zola]] (shop line) or [[unit:Fangirl Gorgon Zola]] / [[unit:MVP Lucifair]] (hand and combat lines).
- Add [[unit:Balrock the Fallen]] to turn leftover fodder into Tier 4–5 Demons every turn.

**Group Stage vs Final Stage.** The official scoring is win 3 / draw 1 / loss 0 over 5 Group rounds, and the top 4 advance. Brimlet's best cards scale with the run's total discards, so you can afford a slightly weaker board in rounds 1–2 while you set up the loop. In the Final Stage you start with 3 Hearts and lose one only on a loss (draws are safe). Stop greeding and make sure every fight has a Revive or Barrier backstop ([[hero:Felicia Evergreen]], [[unit:Auric Mimic]], Hardented Wrath's Barrier).

## Pairing & Jingle Jack runs

Every run activates 3 of your 7 equipped factions plus Jingle Jack's neutrals (official). Brimlet's discard enablers accept **any** unit as fodder, so off-faction cards are never dead. They just get discarded.

- **Neutral glue.** Pair these with Brimlet:
  - [[unit:Sovereign Shakka]] (End Turn: +4/+4 to different allies per faction on board).
  - [[unit:Versatile Hollowed]] (a Graham per faction).
  - [[unit:Thrashing Death Metal]] (a Warhorse per faction when sold).

  All three reward a mixed board, which is the default with 3 factions active.
- **When you want mono-Demon.** Several Brimlet payoffs say "Demons": Mild Gorgon Zola buffs all units, but Fragrant Gorgon Zola, [[unit:Maleficent Chainbreaker]] and most Wraths buff only Demons. [[relic:Book of Doom]] and [[relic:Mystical Vial]] buff a single faction. If you are already deep in Demons, keep the other factions to a few utility pieces.
- **Analysis (not tested data):** these pairings follow from the card text.
  - Factions whose cards create lots of cards, like Brimlet's own Get-a-Demon effects, give you more fodder.
  - Factions that compete for hand space clash with Hand Buff. Saya's Ambush units also scale with the cards in your hand, per the community dealer summary.
  - The Combat Discard line wants many Death and Avenge triggers, so a Death-heavy partner such as Mortimer's Undead helps Web-Hands Doomsayer and Maestro Soulflame fire sooner.

## Counters & weaknesses

- **An empty or clogged hand.** No cards in hand means no discards. A full hand of 6 destroys new cards, and Brimlet hands you many.
- **Temporary combat stats.** The Combat Discard line spikes inside a fight but can look small between turns. Boards that survive the first few attacks can outlast it.
- **Destroy, Capture and transform effects.** These remove your one giant attacker:
  - Jingle Jack's [[unit:Deadly Joke]] destroys the enemy that killed it.
  - Mortimer's [[unit:Bloodiest Mary]] Curses its attacker.
  - Gulfang's Maw family Captures the enemy opposite.
- **Taunt and Barrier walls** soak your first attacks, and Fangirl Gorgon Zola still has to answer Taunt.
- **Slow starts.** Many payoffs need discards that already happened "this game", so an aggressive Group Stage lobby can punish a greedy Brimlet.

## Common mistakes

- **Triggering a discard with an empty hand.** The ability fizzles; this is in the official rules. Keep a Fading or self-copying card in hand before you play Demonologist or Invoker.
- **Leaving no hand space.** Copies, Demons and Coin Spells arrive together, and overflow is destroyed.
- **Mixing up copy types.** "Plain copy" loses buffs and golden status, while "exact copy" keeps them. [[relic:Devil's Gauntlet#Relic_S6_53]] (`Relic_S6_53`) gives *plain* copies.
- **Discarding a Fading card on purpose when the Fading discard was already free.** Fading cards discard themselves at End Turn, so spend your enabler on a different card.
- **Confusing the two cards named "Hellspawn".** One is the Tier 2 Common (the Boundless Hellspawn slot), the other the Tier 4 Rare (the Hellspawn Vanguard slot). Check the tier on the card.
- **Putting Fragrant Gorgon Zola before your Kickstart discarders.** Kickstarts resolve in slot order.

## Sources

- https://wiki.arcanerush.geargames.com/dealer/brimlet (official: card pool, stats, heroes, relic rotation)
- https://wiki.arcanerush.geargames.com/guide/beginner (official: hand size, stages, copy terms, stat permanence)
- https://wiki.arcanerush.geargames.com/guide/overhaul-faq (official: relic and spell rotation, 3-of-7 dealers)
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Discarded and https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Fading (official keyword pages)
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords/Spells (official: shared spell pool)
- https://arcanerushed.app/dealers/brimlet (community: effect text, community tiers, play styles, positioning, hero notes)
- https://arcanerushbook.vercel.app (community: card id mapping credited by arcanerushed)
- https://www.youtube.com/watch?v=OkQWhziFjZs (Vyper, 10 tips: general economy and positioning principles)
- Card-art transcriptions (spells, Traps, Modules, Treasures, Paragons, Guardians): read off the official card images at https://wiki.arcanerush.geargames.com
- Official X account (30 Nov 2026 balance update post, seen via search snippet): https://x.com/ArcaneRushh
