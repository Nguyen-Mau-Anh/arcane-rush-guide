---
title: Getting Started
summary: What ARCANE RUSH is, how one 16-player run plays out from lineup to Final Stage, and a checklist for your first ten games.
order: 1
---

## What the game is

ARCANE RUSH: Auto Battler (also listed as "Arcane Rush: Battlegrounds"), by Gear Games, is a card auto-battler on iOS, Android and Steam. Each run puts **16 players** into a series of 1-vs-1 fights, and the last player standing wins. You never control units in combat. All your decisions happen in the shop between fights: what to buy, what to sell, where to place it, when to upgrade the shop and which hero, relic and spell to take.

Three things set it apart from other auto-battlers:

- **Dealers are your deck.** Each Dealer is one faction with a fixed set of 20 units. Before you queue you equip **7 faction Dealers plus the Neutral Dealer, [[dealer:jingle_jack]]**. Each run draws **3 of your 7** at random. Only those three factions and the Neutral units can appear in your shop (official Beginner Guide and Overhaul FAQ).
- **You choose the card version for every unit.** Each of a Dealer's 20 units comes in 5 or more collectible cards. They share stats and shop tier but have different names, rarities and abilities. You equip one card per unit. See [Deckbuilding and loadouts](./deckbuilding-and-loadouts).
- **Matchmaking is asynchronous.** You fight recorded teams from other players' finished runs, not live opponents, so you can pause a run and come back later. Your finished team is stored on the server for others to fight. Every recorded team is deleted within 30 minutes of a balance patch going live, so you never face a board built under the old numbers (official Beginner Guide → Matchmaking).

## A run at a glance

| Part | What happens | How you lose |
|---|---|---|
| Lineup (before queueing) | Equip 7 faction Dealers + [[dealer:jingle_jack]], with 5 heroes and a 20-card unit loadout on each Dealer | — |
| Run start | The game draws 3 of your 7 faction Dealers. Their units, heroes and relics are the only faction content you will see | — |
| Group Stage | You and 7 other players, 5 rounds. Win = 3 points, Draw = 1, Loss = 0 | Finishing outside the top 4 when the 5 rounds end |
| Final Stage | Everyone starts with 3 Hearts. Only a loss costs a Heart | Reaching 0 Hearts |
| End | The last player standing wins | — |

Each round has two phases: a **Recruit Phase** (shopping) and then a **Combat Phase** (the auto-battle).

## A run, step by step

### 1. The draw: 3 Dealers + Neutral

At the start of the run the game picks 3 faction Dealers from your 7. Their units, plus [[dealer:jingle_jack]]'s Neutral units, make up the shop for this run. The same draw decides which heroes and relics can be offered (Overhaul FAQ).

Derived from the official card pools: every Dealer has 20 units split **3 at Tier 1, 4 at Tier 2, 4 at Tier 3, 4 at Tier 4, 5 at Tier 5**. A run's shop therefore draws from 80 units (3 factions + Neutral, 20 each), and the pool holds 6 copies of each.

### 2. Pick a hero

Heroes are tied to a Dealer, so you are only offered heroes from the 3 Dealers that were drawn. Some heroes are **Passive** and work on their own, for example the Mortimer hero [[hero:Hexa Swampsigh]]: "The first unit you buy each turn costs (1) less Coin." Others are **Active**: you trigger them from the hero button, and some cost coins to use, such as [[hero:Oni-man]] (1 coin). The official guides do not say how many heroes you are offered at the start of a run. See [Heroes, relics and spells](./heroes-relics-spells).

### 3. Recruit Phase: build your team

The official rules:

- You start with **3 coins** and gain 1 more each turn.
- Every unit costs **3 coins** to buy and sells for **1 coin**.
- A **refresh** costs 1 coin and replaces the offer with 3 new units from the pool. **Freeze** keeps the current offer for your next Recruit Phase.
- The shop starts at **Tier 1**. Upgrading it costs coins, and the upgrade cost drops by 1 for every turn you don't upgrade. An upgraded shop offers its own tier and every tier below.
- Your **hand holds 6 cards**, units and spells together. A card you receive while the hand is full is destroyed. In a standard run the spells come from your own cards (Coin Spells, Brews, the Triple Reward Discover and so on); Dealer Spell draws happen only in Clan War and Gauntlet ([details](/guides/heroes-relics-spells#which-modes-use-dealer-spells)).
- Your board has **6 slots**.

Abilities that fire in this phase include [[kw:Play]], [[kw:Sell]], [[kw:Start Turn]], [[kw:End Turn]], [[kw:Combo]] and [[kw:Cheers]]. Any DMG or HP your units gain during the Recruit Phase is **permanent for the rest of the run**.

Full detail: [Economy and shop](./economy-and-shop).

### 4. Combat Phase: watch it resolve

- The side with **more units** attacks first. If both sides have the same number, the first attacker is random.
- Units act in slot order **1 to 6**, top-left to bottom-right. The same order is used for [[kw:Kickstart]] and [[kw:End Turn]] triggers.
- A back-row unit can't be attacked while the unit in front of it is alive.
- The fight ends when one side has no units left. If both last units die at the same moment, the round is a **draw**.
- DMG or HP gained during combat is **temporary** and disappears before the next Recruit Phase, unless the card says the gain is permanent.

Full detail: [Combat and positioning](./combat-and-positioning).

### 5. Group Stage: score points

You play **5 rounds against 7 other players**. A win scores 3 points, a draw 1 and a loss 0. After round 5 the **top 4 advance** and the rest are eliminated. The guide does not say how 16 players are grouped. Two groups of 8 would fit the numbers, but that is not confirmed.

A loss here only costs you points you could have earned. This is the cheapest part of the run in which to take a risk, such as an early shop upgrade.

### 6. Final Stage: protect your Hearts

All finalists start with **3 Hearts**. A loss costs 1 Heart, while **wins and draws cost nothing**. At 0 Hearts you are out, and the last player standing wins the run.

Because a draw is now as good as a win for survival, a board that can at least trade evenly is worth more here than it was in the Group Stage. A few cards key off losses: Gorm's Tier 5 relic [[relic:Yak's Saddle]], in the version used by the seasonal rotations, reads "When you lose a heart, get an exact copy of one of your units. (1 use left!)"

## Dealers and the 3-of-7 draw

Because the draw is random, every Dealer you equip has to be one you can win with. The odds below are simple combinatorics on "3 of 7, chosen at random":

| Question | Chance |
|---|---|
| A specific Dealer is in the run | 3/7 ≈ 43% |
| At least one of your two favourite Dealers is in | 25/35 ≈ 71% |
| Both of two specific Dealers are in (for a two-faction plan) | 5/35 ≈ 14% |
| A specific trio is drawn | 1/35 ≈ 3% |

What follows from these odds:

- Don't build your lineup around a single two-faction combo. You will see that pairing in only about one run in seven.
- [[dealer:jingle_jack]] is in **every** run. Neutral cards that reward mixing factions are always available, for example [[unit:Sovereign Shakka]] ("End Turn: Give different allies +4/+4 for each different faction on the board."). You cannot remove him from your lineup (Overhaul FAQ). Jingle Jack has no heroes and no relics.
- The faction Dealers are [[dealer:thunk]] (Orc), [[dealer:roni]] (Elf), [[dealer:fiddle]] (Goblin), [[dealer:brimlet]] (Demon), [[dealer:saya]] (Ninja), [[dealer:gorm]] (Nord), [[dealer:tuck]] (Pirate), [[dealer:barmund]] (Dwarf), [[dealer:gulfang]] (Dragon), [[dealer:xochi]] (Aztec), [[dealer:mimi]] (Gnome), [[dealer:mortimer]] (Undead) and [[dealer:elyra]] (Arcanist).
- New Dealers unlock when you reach a Division threshold on the Ranked Path, open a set number of Packs, or open an Event Pack that contains the Dealer's cards. Meeting any one condition unlocks the Dealer (Overhaul FAQ).
- The "Main Dealer" setting is cosmetic only (Overhaul FAQ).

## Heroes in one paragraph

Heroes are Dealer-specific, and **exactly 5 must be equipped on each Dealer** (Overhaul FAQ). Equip 5 on every Dealer in your lineup, because any 3 of them can come up. The official data holds 546 heroes: 114 Common, 200 Rare, 153 Epic and 79 Legendary. Heroes come mainly from Hero Packs opened with Hero Tokens, plus reward tracks. Hero choice is mostly about economy (cheaper buys, refreshes or upgrades) or a board-wide effect that matches your Dealer's plan. Details and community picks are in [Heroes, relics and spells](./heroes-relics-spells).

## Words the game uses precisely

These definitions are from the official Beginner Guide:

- **Permanent vs temporary stats:** gains in the Recruit Phase last for the run. Gains in combat last only for that combat, unless the card says "permanently".
- **This Game vs This Turn:** "This Game" counts every occurrence since the run began. "This Turn" counts only the current Recruit or Combat Phase.
- **Plain copy:** the non-golden base card, even when the copied unit is golden. **Plain golden copy:** a golden base card. **Copy:** the base card, golden if the original was golden. **Exact copy:** copies everything.

## Your first 10 games: a checklist

1. **Set up every Dealer before you queue.** Use **CARD QUICK EQUIP** on each Dealer's UNITS screen. It equips your rarest owned card for every unit. Then make sure 5 heroes are equipped on every Dealer.
2. **Learn one plan per Dealer.** Every Dealer page on this site has a short summary of what the faction is trying to do. As examples, [[dealer:thunk]] stacks attack triggers and [[dealer:mortimer]] chains deaths. You don't need more than one plan per Dealer at first.
3. **Spend your coins every turn.** No official rule says that unspent coins carry over. The Mortimer hero [[hero:Cryptomancer]] has the ability "Your unspent Gold carries over to next turn", which suggests that normally they don't.
4. **Keep one hand slot open.** Cards you receive while the hand is full are destroyed. That includes Triple Rewards (the Discover you get for playing a Golden), Coin Spells and copies that abilities put in your hand.
5. **Fill the board.** More units means you attack first, and many payoffs count your board.
6. **Look for triples.** A third copy merges into a Golden unit. Playing the Golden gives you a Discover one tier above your shop. See [Golden units and scaling](./golden-units-and-scaling).
7. **Hover every keyword you don't know.** Start with the ones that decide targeting: [[kw:Taunt]], [[kw:Flying]], [[kw:Stealth]] and [[kw:Ranged]].
8. **Take risks in the Group Stage, play safe in the Final Stage.** Group Stage losses only cost points. In the Final Stage every loss costs a Heart.
9. **Check your opponent's hero.** A hero ability can explain a board that looks impossible.
10. **When a loss surprises you, rewatch it and look at three things:** who attacked first, which slot was exposed, and whether a [[kw:Kickstart]] or [[kw:Death]] effect turned the fight.

## Sources

- https://wiki.arcanerush.geargames.com/guide/beginner (official: run, stages, phases, economy, hand size, merging, terminology, matchmaking)
- https://wiki.arcanerush.geargames.com/guide/overhaul-faq (official: dealers, lineup, heroes, unlocks, Main Dealer)
- https://wiki.arcanerush.geargames.com (official: game description, dealer card pools, hero data)
- https://arcanerushed.app (community: rules summary, dealer plans)
