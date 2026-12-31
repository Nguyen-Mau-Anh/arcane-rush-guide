// Combo + matchup analysis datasets: src/data/combos/<route>.json and src/data/matchups/<route>.json
export type PieceType = 'unit' | 'hero' | 'relic' | 'spell' | 'item' | 'keyword' | 'kw'

export interface Piece {
  type: PieceType
  name: string
  id?: string
  role?: string
}

export interface Combo {
  id: string
  name: string
  category: string // engine | pair | hero | relic | spell | economy | golden | neutral | cross-faction
  rating: string // S | A | B | C
  pieces: Piece[]
  howItWorks: string[]
  timing?: { shopTier?: number | string; turn?: string; stage?: string } | string
  positioning?: string
  payoff?: string
  counters?: string[]
  notes?: string
  verified?: boolean
  partners?: string[]
}

export interface GamePlan {
  name: string
  opener?: string
  midgame?: string
  endgame?: string
  keyPieces?: string[]
  heroes?: string[]
  relics?: string[]
  loadout?: { card: string; budget?: string; why?: string }[]
  /** final board in slot order: 1-3 front row, 4-6 back row. A seat is a card, or `open` text when it depends on the run */
  board?: { card?: string; open?: string }[]
}

export interface DealerCombos {
  dealer: string
  faction?: string
  asOfSeason?: string | number
  summary?: string
  triggers?: { trigger: string; enablers: string[]; payoffs: string[]; notes?: string }[]
  combos: Combo[]
  economy?: { summary?: string; loop?: string[]; bestCoinCards?: string[]; refreshTips?: string[]; upgradeTiming?: string }
  goldenPriorities?: { name: string; why: string }[]
  gamePlans?: GamePlan[]
}

export interface Matchup {
  opponent: string
  score: number // -2 (hard counter against us) … +2 (we are strongly favored)
  verdict: string
  why: string
  howToWin?: string[]
  positioning?: string
  threats?: string[]
  tech?: string[]
}

export interface Pairing {
  partner: string
  rating: string
  why: string
  crossCombos?: { name: string; pieces: Piece[]; howItWorks: string | string[] }[]
}

export interface DealerMatchups {
  dealer: string
  vs: Matchup[]
  pairings?: Pairing[]
}

const comboFiles = import.meta.glob('../data/combos/*.json', { import: 'default' }) as Record<string, () => Promise<DealerCombos>>
const matchupFiles = import.meta.glob('../data/matchups/*.json', { import: 'default' }) as Record<string, () => Promise<DealerMatchups>>

export function loadDealerCombos(route: string): Promise<DealerCombos | null> {
  const f = comboFiles[`../data/combos/${route}.json`]
  return f ? f() : Promise.resolve(null)
}
export function loadDealerMatchups(route: string): Promise<DealerMatchups | null> {
  const f = matchupFiles[`../data/matchups/${route}.json`]
  return f ? f() : Promise.resolve(null)
}
export async function loadAllCombos(): Promise<DealerCombos[]> {
  return (await Promise.all(Object.values(comboFiles).map(f => f()))).filter(Boolean)
}
export async function loadAllMatchups(): Promise<DealerMatchups[]> {
  return (await Promise.all(Object.values(matchupFiles).map(f => f()))).filter(Boolean)
}
export const hasCombos = Object.keys(comboFiles).length > 0

export const CATEGORY_LABEL: Record<string, string> = {
  engine: 'Engines',
  pair: 'Two-card synergies',
  hero: 'Hero combos',
  relic: 'Relic combos',
  spell: 'Spell combos',
  economy: 'Economy & profit',
  golden: 'Golden breakpoints',
  neutral: 'Neutral glue',
  'cross-faction': 'Cross-faction',
}
export const CATEGORY_ORDER = ['engine', 'pair', 'hero', 'relic', 'spell', 'economy', 'golden', 'neutral', 'cross-faction']
export const RATING_ORDER: Record<string, number> = { S: 0, A: 1, B: 2, C: 3 }

export function timingText(t: Combo['timing']): string {
  if (!t) return ''
  if (typeof t === 'string') return t
  return [t.shopTier != null ? `Shop tier ${t.shopTier}` : '', t.turn ?? '', t.stage ?? ''].filter(Boolean).join(', ')
}
