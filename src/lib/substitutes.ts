// Finds stand-ins for a card on a game plan's final board.
//
// Two different problems, two different answers:
//  - You don't OWN the card: equip another version of the same unit slot (family).
//  - You own it but the shop hasn't offered it: seat a different card from the same loadout that does the same job.
// "Same job" is read from the card text, so suggestions follow the data when cards are reworked.
import type { GamePlan } from './combos'
import type { Unit } from './data'

const JOBS: [label: string, re: RegExp][] = [
  // faction mechanics
  ['gives MegaMods', /mega-augment|gives? .*megamod/i],
  ['pays off MegaMods', /(for each|your) megamod/i],
  ['gives Modules', /\baugment (spell|the|a|it)|(give|gain|get)[^.:]*\bmodules?\b/i],
  ['pays off Modules', /for each module|each module|gains? a module|give a module to/i],
  ['gives Link', /give[^.]*\blink\b|^link\b/i],
  ['applies Frostbite', /frostbite (it|me|the|an?|all|\d)|then frostbite/i],
  ['pays off Frostbite', /(applied|receives?|time you applied) frostbite|frostbite is applied|dmg is reduced to 0/i],
  ['triggers Survive', /trigger[^.]*survive/i],
  ['works on Survive', /\bsurvive:/i],
  ['makes Brews', /(get|give|gain)[^.]*\bbrews?\b/i],
  ['works on Cheers', /\bcheers:/i],
  ['pays off Brews', /for each brew|brews? (give|are|is)/i],
  ['discards', /\bdiscard (a|your|\d|the|them|it|all|to)|then discard/i],
  ['pays off discards', /discarded:|(is|you|have) discard(ed)?\b|for (each|every)[^.]*discarded/i],
  ['devours', /\bdevour (a|it|them|an|the)|devours me/i],
  ['pays off devours', /devoured/i],
  ['works on Dragon Jam', /dragon jam/i],
  ['opens or gets Treasures', /(get|open)[^.]*treasure/i],
  ['works on Plunder', /plunder/i],
  ['places Bounties', /(place|give|put)[^.]*bount(y|ies)/i],
  ['pays off Bounties', /(with a|each|when a) bounty|bounty is placed/i],
  ['pays off selling', /when you sell|mutiny|sold this/i],
  ['makes Offerings', /offering spell/i],
  ['speeds up Rituals', /reduce[^.]*ritual/i],
  ['pays off Rituals', /ritual is (triggered|reduced)|trigger[^.]*ritual/i],
  ['works on Ritual', /ritual\(\d+\)/i],
  ['sacrifices', /\bsacrifice (a|me|all|the|an|your|\d)/i],
  ['pays off sacrifices', /sacrificed/i],
  ['makes Guardians or Paragons', /discover a (guardian|paragon)|summon[^.]*(guardian|paragon)|get a[^.]*(guardian|paragon)/i],
  ['casts or makes Focus Spells', /\bfocus:|recast|get[^.]*focus spell/i],
  ['pays off spells cast', /channel\(|focus spells? you cast|when you cast/i],
  ['works on Combo', /\bcombo:/i],
  ['pays off Combos', /for each combo|trigger[^.]*combo/i],
  ['pays off cards played', /for each[^.]*played|when you play/i],
  ['works on Heckle', /heckle/i],
  ['applies Poison', /poisoned/i],
  ['summons Traps', /summon[^.]*trap/i],
  ['works on Requiem', /requiem/i],
  ['works on Ambush', /ambush/i],
  ['summons from your hand', /hand[^.]*summon|summon[^.]*from your hand/i],
  ['buffs your hand', /(units|ninja|demons?)?[^.]*in (your )?hand[^.]*\+\d|\+\d[^.]*in your hand/i],
  ['pays off summons', /when(ever)? (you|an? [^.:]*(is|are)) summon|summoned (in|this) combat|(ninja|dragon|undead)( ally)? is summoned/i],
  ['makes Cursed units', /(summon|give)[^.]*cursed/i],
  ['pays off damage taken', /takes damage/i],
  ['pays off deaths', /avenge|when an? [^.:]*(ally|orc|gnome|goblin|undead|zombie|yeti)[^.:]*dies|that died/i],
  // general jobs
  ['repeats other abilities', /trigger[^.]*(death|kickstart|play|abilit)|triggers? (an (extra|additional) time|twice)|trigger it again/i],
  ['sets off extra attacks', /attacks? (immediately|first)|, i attack\b/i],
  ['works on Rage', /\brage\b/i],
  ['pays off attacks', /when an? [^.:]*attacks|for each attack|attack (and|or) slay/i],
  ['works on Slay', /\bslay\b/i],
  ['summons bodies', /\bsummons? (a|an|\d|it|its|the|from)/i],
  ['captures units', /\bcapture\b/i],
  ['holds the front with Taunt', /(^|\. ?)taunt\b/i],
  ['gives Barrier', /(give|gain)[^.]*barrier/i],
  ['soaks a hit with Barrier', /(^|\. ?)barrier\./i],
  ['gives or has Multistrike', /multistrike/i],
  ['gives or has Revive', /revive/i],
  ['gives keywords', /random keyword/i],
  ['hits several enemies', /cleave|(split across|to all) enem/i],
  ['deals direct damage', /\bdeal\b[^.]*dmg/i],
  ['pierces or flies', /piercing|flying|overwhelm|stealth/i],
  ['attacks without being hit back', /ranged/i],
  ['steals or doubles DMG', /double (my|its|their|the)|dmg of the|(give|half|gain)[^.]* (my|its) dmg/i],
  ['makes coins', /coins?\b/i],
  ['makes golden cards', /golden/i],
  ['finds more cards', /discover|refresh|\bget (an?|\d) (?!(exact|extra|brew|treasure|coin|module|augment|mega|taunt|recall|offering|blessing|warhorse)|[^.]*spell)/i],
  ['replays cards', /return[^.]*hand|recall/i],
  ['buffs the shop', /in the shop/i],
  ['buffs the whole board for good', /(your|allies|different allies|gnomes|dragons|everywhere)[^.]*\+\d+[^.]*permanently|everywhere \+\d/i],
  ['buffs a row', /(my|front|back) row[^.]*(\+\d|multistrike)/i],
  ['buffs one ally', /(an ally|a random ally|ally to my (left|right)|in front of me)[^.]*(\+\d|stats|dmg)/i],
  ['buffs the whole board', /(your (units|allies|[a-z]+s)|(give|to) (all )?(different )?allies|allies gain|dragon allies)[^.]*(\+\d|my dmg|for each)/i],
  ['grows itself for good', /(me|gain) \+\d+[^.]*permanently/i],
  ['grows itself', /(give me|gain|has) \+\d/i],
]
const TIMING = ['Play', 'Sell', 'Start Turn', 'End Turn', 'Kickstart', 'Attack', 'Death', 'Hurt']
const GRADE: Record<string, number> = { S: 0.3, A: 0.2, B: 0.1 }

const jobCache = new WeakMap<Unit, string[]>()
export function jobsOf(u: Unit): string[] {
  let jobs = jobCache.get(u)
  if (!jobs) {
    const text = u.effect ?? ''
    jobs = JOBS.filter(([, re]) => re.test(text)).map(([label]) => label)
    jobCache.set(u, jobs)
  }
  return jobs
}

export interface Substitute {
  unit: Unit
  kind: 'same-slot' | 'same-job'
  /** the most specific job both cards do; null when only the unit slot matches */
  job: string | null
  /** does the card's most distinctive job, not just one of its lesser ones */
  core: boolean
  score: number
}
export interface BoardSeat {
  open?: string
  card?: Unit
  subs: Substitute[]
}

/** Jobs few cards do say more about a card than "buffs the board", so rare ones weigh more. */
function jobWeights(pool: Unit[]): Map<string, number> {
  const n = new Map<string, number>()
  for (const u of pool) for (const j of jobsOf(u)) n.set(j, (n.get(j) ?? 0) + 1)
  return new Map([...n].map(([j, c]) => [j, Math.log(1 + pool.length / c)]))
}

function compare(a: Unit, b: Unit, w: Map<string, number>) {
  const ja = jobsOf(a)
  const jb = jobsOf(b)
  const weigh = (xs: string[]) => xs.reduce((s, j) => s + (w.get(j) ?? 0), 0)
  const shared = ja.filter(j => jb.includes(j)).sort((x, y) => (w.get(y) ?? 0) - (w.get(x) ?? 0))
  const overlap = shared.length ? weigh(shared) / Math.sqrt(weigh(ja) * weigh(jb)) : 0
  const timing = TIMING.some(t => a.keywords.includes(t) && b.keywords.includes(t)) ? 0.15 : 0
  const main = [...ja].sort((x, y) => (w.get(y) ?? 0) - (w.get(x) ?? 0))[0]
  return { job: shared[0] ?? null, core: !!main && shared[0] === main, overlap, score: overlap + timing + (GRADE[b.communityTier ?? ''] ?? 0) - Math.abs(a.tier - b.tier) * 0.05 }
}

const NEUTRAL = 'jingle_jack'
const MIN_OVERLAP = 0.25
/** Too common to justify spending a seat on a neutral card. */
const GENERIC = new Set(['buffs the whole board', 'buffs the whole board for good', 'buffs one ally', 'grows itself', 'grows itself for good', 'summons bodies', 'finds more cards'])

export function boardSeats(plan: GamePlan, dealer: string, units: Unit[]): BoardSeat[] {
  const find = (name: string) =>
    units.find(u => u.name === name && u.dealer === dealer && u.inPool) ?? units.find(u => u.name === name && u.dealer === NEUTRAL && u.inPool)
  const pool = units.filter(u => u.inPool && (u.dealer === dealer || u.dealer === NEUTRAL))
  const w = jobWeights(pool.filter(u => u.dealer === dealer))
  const budget = new Map((plan.loadout ?? []).map(l => [l.card, l.budget]))
  const seated = (plan.board ?? []).map(s => (s.card ? find(s.card) : undefined))
  const seatedFamilies = new Set(seated.map(u => u?.family))
  // only cards you equipped can turn up in the shop; neutrals are always there
  const equipped = [
    ...(plan.loadout ?? []).map(l => find(l.card)).filter((u): u is Unit => !!u),
    ...pool.filter(u => u.dealer === NEUTRAL && dealer !== NEUTRAL),
  ].filter(u => !seatedFamilies.has(u.family))

  return (plan.board ?? []).map((seat, i) => {
    const card = seated[i]
    if (!card) return { open: seat.open ?? seat.card, subs: [] }
    const by = (a: Substitute, b: Substitute) => Number(b.core) - Number(a.core) || b.score - a.score
    const sameSlot = pool
      .filter(u => u.family === card.family && u.id !== card.id)
      .map((unit): Substitute => {
        const c = compare(card, unit, w)
        return { unit, kind: 'same-slot', job: c.job, core: c.core, score: c.score + (budget.get(card.name) === unit.name ? 0.25 : 0) }
      })
      .sort(by)
    const families = new Set<string | undefined>()
    const sameJob = equipped
      .map(unit => ({ unit, ...compare(card, unit, w) }))
      .filter(c => c.overlap >= MIN_OVERLAP && (c.unit.dealer === dealer || !GENERIC.has(c.job ?? '')))
      .map((c): Substitute => ({ unit: c.unit, kind: 'same-job', job: c.job, core: c.core, score: c.score - (c.unit.dealer === dealer ? 0 : 0.2) }))
      .sort(by)
      .filter(s => !families.has(s.unit.family) && families.add(s.unit.family))
    const fitting = sameSlot.filter(s => s.job)
    return { card, subs: [...(fitting.length ? fitting.slice(0, 3) : sameSlot.slice(0, 1)), ...sameJob.slice(0, 3)] }
  })
}

/** Cards doing the main job first, whichever slot they come from; the same slot breaks ties. */
function fallbackOrder(subs: Substitute[]): Substitute[] {
  const rank = (s: Substitute) => (s.core ? 0 : s.job ? 2 : 4) + (s.kind === 'same-slot' ? 0 : 1)
  return [...subs].sort((a, b) => rank(a) - rank(b))
}

/** Who actually sits in each seat, given the cards the reader said they don't have. Never seats one unit slot twice. */
export function resolveBoard(seats: BoardSeat[], missing: ReadonlySet<string>): (Unit | null)[] {
  const used = new Set<string | undefined>()
  const out = seats.map(s => {
    if (!s.card || missing.has(s.card.id)) return null
    used.add(s.card.family)
    return s.card
  })
  seats.forEach((s, i) => {
    if (!s.card || out[i]) return
    const pick = fallbackOrder(s.subs).find(x => !missing.has(x.unit.id) && !used.has(x.unit.family))
    if (!pick) return
    used.add(pick.unit.family)
    out[i] = pick.unit
  })
  return out
}
