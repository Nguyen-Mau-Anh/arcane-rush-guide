---
title: Combat and Positioning
summary: How a fight resolves (who attacks first, attack order, targeting, back-row protection and keyword interactions) and the placement principles that follow from those rules.
order: 3
---

> **What counts as verified here.** Rules marked **Official** come from the official Beginner Guide or the official keyword text. Rules marked **Community-tested** are recorded by the community tool arcanerushed.app as confirmed by players, but the game doesn't print them. Nothing else is stated as a rule.

## The board

```
          left   middle   right
 front  [  1  ]  [  2  ]  [  3  ]
 back   [  4  ]  [  5  ]  [  6  ]
```

- **Official:** Units act in order 1 → 6, "from top left to bottom right". The same order runs **attacks, [[kw:Kickstart]] triggers and [[kw:End Turn]] triggers**.
- **Official:** A back-row unit "can only be attacked if the unit in front of them dies first."
- **Community-tested:** Protection works **by column**. Slot 1 covers 4, 2 covers 5 and 3 covers 6. If slot 2 is empty or dead, slot 5 can be attacked even while slots 1 and 3 still stand.

Card text uses these positions by name, so learn them:

| Phrase in card text | Slot(s) | Example (official text) |
|---|---|---|
| front-left | 1 | [[relic:Skab's Shield]] (rotation version): "Kickstart: Give your front-left ally Barrier." |
| back-right | 6 | [[hero:Rin Shadowstrike]]: "Kickstart: Give your back-right unit Stealth and double its DMG." |
| my row / front row | 1–3 or 4–6 | [[unit:Uruk Captain]]: "Kickstart: Give Orc allies in my row Multistrike and Rage." |
| ally to my left | the slot one to the left | [[unit:Charging Unity]]: "Kickstart: Give the ally to my left Revive." |
| column / opposite | same column | [[kw:Piercing]]: "When attacking, this unit deals its damage to enemies in its target's column."; [[unit:Roosted Maw]]: "Kickstart: Capture the enemy opposite to me." |

## How a fight resolves

1. **Start of combat.** [[kw:Kickstart]] abilities fire in slot order 1 → 6 (Official). The guides don't say whose Kickstarts resolve first.
2. **Who swings first.** The player with **more units on the board** attacks first. A tie is decided at random (Official). A full board therefore usually wins the first swing.
3. **Alternating attacks.** The two sides take turns, one attack each, in slot order 1 → 6 (Community-tested; the official guide gives the order within a side).
4. **An attack is a trade.** The attacker deals its DMG to the target and takes the target's DMG back. The official [[kw:Ranged]] text ("doesn't take damage back when it attacks") and [[kw:First Strike]] text ("I strike my target before taking DMG from it") only make sense if return damage is the default.
5. **Target choice.** Among the targets it is allowed to hit, the attacker picks one **at random**, with equal odds (Community-tested). You can't aim, but you can limit what is legal: see Taunt below.
6. **Deaths and triggers.** [[kw:Death]], [[kw:Avenge (X)]], [[kw:Hurt]], [[kw:Survive]], [[kw:Slay (X)]] and similar effects fire as the fight goes on.
7. **Summons take a slot.** A unit summoned into a dead unit's slot takes that slot's place in the attack order (Community-tested). A summon with no free slot is lost. Many cards add "when you have space" for this reason.
8. **The end.** The fight ends when one side has no units left. If both last units die at the same time, it is a **draw** (Official).

Stats gained during combat disappear before the next Recruit Phase unless the card says "permanently" (Official).

## Keywords by job

### Who can be hit

| Keyword | Official text | Community-tested detail |
|---|---|---|
| [[kw:Taunt]] | "This unit provokes enemies into attacking it first." | Ignores back-row protection: a Taunt unit in slot 4 is as exposed as one in slot 1 |
| [[kw:Flying]] | "This unit targets enemies in the back row (if possible)." | Still has to attack enemy Taunt units first |
| [[kw:Stealth]] | "I cannot be targeted until after I attack." | Can't be attacked directly while a non-Stealth ally stands, and loses Stealth when it attacks. Doesn't stop Cleave splash, Overwhelm spill or ability damage |
| [[kw:Ranged]] | "This unit doesn't take damage back when it attacks." | Doesn't reach the back row by itself. Ranged + Flying does (Taunt still first) |

### How much damage lands, and where

| Keyword | Official text | Community-tested detail |
|---|---|---|
| [[kw:Cleave]] | "This unit also deals damage to enemies adjacent to the target." | Hits row neighbours only, at full damage: hitting slot 2 also hits 1 and 3 |
| [[kw:Piercing]] | "When attacking, this unit deals its damage to enemies in its target's column." | — |
| [[kw:Overwhelm]] | "This unit deals excess damage to a random enemy." | Spills once to one random enemy, with no chain |
| [[kw:Multistrike]] | "This unit attacks twice." | Picks a new target for the second attack |
| [[kw:First Strike]] | "When attacking, I strike my target before taking DMG from it." | Avoids the return hit only if the attack kills the target. Does nothing when defending |

### Staying alive

| Keyword | Official text | Community-tested detail |
|---|---|---|
| [[kw:Barrier]] | "The first time this unit takes damage, ignore it." | Removed by the first damage of any kind: an attack, splash, spill or ability |
| [[kw:Revive]] | "Resurrects with 1 HP the first time it dies." | — |
| [[kw:Rage]] | "This unit's HP cannot be reduced below 1 while it attacks." | Protects only during its own attack, not when it is attacked |
| [[kw:Berserk]] | "Your damage is reduced before your HP." | Incoming damage comes off DMG before HP |
| [[kw:Mend]] | "If this unit's HP is below half, remove its negative status effects, then restore its HP to full and remove Mend." | — |
| [[kw:Link]] | "When a Gnome ally takes damage, allies with Link split the damage instead." | — |
| [[kw:Blood Bond]] | "Damage I take is also dealt to another ally with Blood Bond." | [[unit:Crimson Tonalli]] gives it to an *enemy* |

### Status effects you inflict

| Keyword | Official text |
|---|---|
| [[kw:Frostbite]] | "This unit's DMG is reduced to 0. Frostbite is removed after it attacks or takes damage." |
| [[kw:Cursed]] | "This unit dies immediately after it attacks." |
| [[kw:Confused]] | "The next time I attack, deal half my damage to a random ally first." (Community note: only Goblin units apply it.) |
| [[kw:Poisoned]] | "After this unit is damaged, it takes DMG equal to the total DMG it received this combat. DMG from Poisoned cannot kill." (Community note: only Goblin units apply it.) |

Cursed also works as a tool on your own units. [[dealer:mortimer]] uses self-Cursed units to set off its own Death payoffs. On the defensive side, [[unit:Bloodiest Mary]] reads "Ongoing: Before this is attacked, give the attacking enemy Cursed."

## Positioning principles

Each principle below follows from a rule above. Slot-by-slot advice for each faction is on the Dealer pages.

### 1. Go wide unless you summon

More units means you attack first, and many payoffs count your board. The exception is a plan built on summons, since a summon needs a free slot and a dying unit only frees its own. The community planner advises leaving 1–2 slots open for multi-summon cards like [[unit:Funkadelic Noxious Drake]] ("Death: Summon 3 different Dragons…").

### 2. Slot order is trigger order: enablers go first

Kickstart and End Turn effects resolve 1 → 6, so a unit that **sets something up** should sit before the units that **use it**:

- [[unit:Uruk Captain]] hands out Multistrike and Rage to its row at Kickstart, so put the Orcs you want boosted in its row.
- Gorm's community plan puts Frostbite sources early so that [[unit:Glacial Gains: Warcry]] counts them when Nords attack.
- Barmund's [[unit:Brew-Mammy Boima]] passes Brews "to the ally to my left" at End Turn. The community advice is to put a Brew payoff on her left.

### 3. Things meant to die go in front, often with Taunt

Death payoffs only work if the unit dies, and early deaths fire them sooner:

- [[unit:Shay Everlight]] already has Taunt and spreads keywords on death.
- [[unit:Hunting Wolf Gang]] has Taunt and Berserk, and its Death gives your team permanent stats.
- The community warns against putting [[kw:Rage]] on a unit that is supposed to die, such as [[unit:Trophy-Toasting Grimsnout]].

### 4. Things that count deaths go late

[[kw:Avenge (X)]] units, such as [[unit:Twinfang Alpha]] with "Avenge(5): I double my DMG…", want allies to die first. Put them at the back of the order, where they are also protected.

### 5. Protect carries by column, and know what gets around it

Your best unit belongs in the back row, behind a durable front-liner **in the same column**. Remember the ways around that protection:

- Enemy [[kw:Flying]] aims at the back row.
- [[kw:Piercing]] hits the whole column.
- A Taunt you placed in the back row gives up its own protection.
- [[hero:Barbarian Jordani]] (Fiddle) makes enemy units swap rows at Kickstart and deals double damage to the back row.

### 6. Respect splash shapes

[[kw:Cleave]] hits a row, so don't put two fragile key units next to each other in front against a Cleave board. [[kw:Piercing]] hits a column, so against Elyra's Piercing units the front-and-back pairing in one column is the weak point.

### 7. Corner slots are hero and relic targets

Many effects name a corner:

- Front-left: [[relic:Naughty Spanker#Relic_SK_4_4]], [[hero:Lucira the Enchanter]], [[hero:Leroy Soulfyre]], [[relic:Skab's Shield]], [[relic:Oni Spirit#Relic_SK_7_1]].
- Back-right: [[hero:Rin Shadowstrike]], [[hero:Vesper the Silent]], [[relic:Vyper Shroom]], [[hero:Slythor the Feastmaster]].

Before combat, check that the right unit is sitting in the named slot.

### 8. Make the defender's random pick work for you

Targets are chosen at random among legal ones, so a single Taunt unit draws every attack until it dies. Two Taunts split the attacks. Give Taunt to the unit you *want* hit: a Death payoff, a Barrier holder or a [[kw:Revive]] unit.

## Clan War: combat with memory

Official Clan War rules change how some of this plays on War Day:

- Damage you deal to an enemy defense team **stays** until that team is defeated.
- Counters like "Once per Combat" on a defense team reset only when the team is eliminated.
- A defense team's Kickstart abilities trigger only the first time it is attacked, or again after it has been eliminated and reset.
- At halftime, and after a full wipe of a clan's defenses, dead defense teams come back in their start-of-war state.

For a defense team, this makes Kickstart-heavy and "once per combat" boards weaker after the first attack. Durable, permanently buffed stats hold up better.

## Sources

- https://wiki.arcanerush.geargames.com/guide/beginner (official: board order, first attacker, back-row rule, draws, permanent vs temporary stats)
- https://wiki.arcanerush.geargames.com/tips&tricks/keywords (official keyword text)
- https://wiki.arcanerush.geargames.com/guide/clan-war (official: War Day combat rules)
- https://arcanerushed.app (community-tested targeting rules, keyword interactions, dealer positioning notes)
