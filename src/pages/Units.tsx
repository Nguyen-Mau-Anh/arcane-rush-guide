import { useEffect, useMemo, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { Drawer, Img, NO_ART, UnitDetail } from '../components/Details'
import { dealerName, norm, rarityKey, rarityLabel, RARITY_ORDER, type Unit } from '../lib/data'
import { useDocumentTitle, useIndexes, useQueryState } from '../lib/hooks'

const PAGE = 120

export function useCardParam(key = 'card') {
  const [params, setParams] = useSearchParams()
  const id = params.get(key)
  const set = (v: string | null) => {
    const next = new URLSearchParams(params)
    if (v) next.set(key, v)
    else next.delete(key)
    next.delete('ref')
    setParams(next, { replace: !v })
  }
  return [id, set] as const
}

export function UnitTile({ u, golden, onOpen }: { u: Unit; golden?: boolean; onOpen: (id: string) => void }) {
  return (
    <button type="button" className={`tile rarity-${rarityKey(u.rarity)}`} onClick={() => onOpen(u.id)} aria-label={`${u.name}, tier ${u.tier}`}>
      <Img src={golden ? u.goldenImage : u.image} alt="" fallback={NO_ART} />
      <span className="tile-name">{u.name}</span>
      <span className="tile-meta">
        T{u.tier} · <span className="stat stat-atk">{golden ? u.goldenAttack : u.attack}</span>/
        <span className="stat stat-hp">{golden ? u.goldenHealth : u.health}</span> · {u.race}
      </span>
    </button>
  )
}

export default function Units() {
  useDocumentTitle('Units')
  const idx = useIndexes()
  const [q, setQ] = useQueryState('q')
  const [dealer, setDealer] = useQueryState('dealer')
  const [tier, setTier] = useQueryState('tier')
  const [rarity, setRarity] = useQueryState('rarity')
  const [kw, setKw] = useQueryState('kw')
  const [sort, setSort] = useQueryState('sort', 'tier')
  const [pool, setPool] = useQueryState('pool', 'all')
  const [golden, setGolden] = useState(false)
  const [limit, setLimit] = useState(PAGE)
  const [cardId, setCard] = useCardParam()
  const [params] = useSearchParams()
  const ref = params.get('ref')
  const refId = params.get('id')

  useEffect(() => {
    if (ref && idx) {
      const u = (refId ? idx.unitById.get(refId) : undefined) ?? idx.unitByName.get(ref)
      if (u) setCard(u.id)
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ref, refId, idx])
  useEffect(() => setLimit(PAGE), [q, dealer, tier, rarity, kw, sort, pool])

  const allKeywords = useMemo(() => {
    const s = new Set<string>()
    idx?.units.forEach(u => u.keywords.forEach(k => s.add(k)))
    return [...s].sort()
  }, [idx])

  const list = useMemo(() => {
    if (!idx) return []
    const nq = norm(q)
    let xs = idx.units.filter(
      u =>
        (!dealer || u.dealer === dealer) &&
        (!tier || String(u.tier) === tier) &&
        (!rarity || rarityKey(u.rarity) === rarity) &&
        (!kw || u.keywords.includes(kw)) &&
        (pool !== 'pool' || u.inPool) &&
        (!nq || norm(`${u.name} ${u.effect ?? ''} ${u.race} ${u.keywords.join(' ')}`).includes(nq)),
    )
    xs = [...xs].sort((a, b) => {
      if (sort === 'name') return a.name.localeCompare(b.name)
      if (sort === 'attack') return (b.attack ?? 0) - (a.attack ?? 0)
      if (sort === 'health') return (b.health ?? 0) - (a.health ?? 0)
      if (sort === 'rarity') return (RARITY_ORDER[rarityKey(b.rarity)] ?? -1) - (RARITY_ORDER[rarityKey(a.rarity)] ?? -1) || a.tier - b.tier
      return a.tier - b.tier || (a.dealer ?? '').localeCompare(b.dealer ?? '') || a.name.localeCompare(b.name)
    })
    return xs
  }, [idx, q, dealer, tier, rarity, kw, sort, pool])

  const open = cardId && idx ? idx.unitById.get(cardId) : null

  return (
    <>
      <div className="page-head">
        <h1>Units</h1>
        <p>
          Every unit card from every dealer, with normal and golden stats. Many cards come in several versions — open one to compare them.
        </p>
      </div>
      <div className="filters">
        <label className="field">
          Search
          <input type="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Name, effect, race…" />
        </label>
        <label className="field">
          Dealer
          <select value={dealer} onChange={e => setDealer(e.target.value)}>
            <option value="">All dealers</option>
            {idx?.dealers.map(d => (
              <option key={d.route} value={d.route}>
                {d.name} ({d.faction})
              </option>
            ))}
          </select>
        </label>
        <label className="field">
          Tier
          <select value={tier} onChange={e => setTier(e.target.value)}>
            <option value="">All tiers</option>
            {[1, 2, 3, 4, 5].map(t => (
              <option key={t} value={t}>
                Tier {t}
              </option>
            ))}
          </select>
        </label>
        <label className="field">
          Rarity
          <select value={rarity} onChange={e => setRarity(e.target.value)}>
            <option value="">All rarities</option>
            {['common', 'rare', 'epic', 'legendary'].map(r => (
              <option key={r} value={r}>
                {rarityLabel(r)}
              </option>
            ))}
          </select>
        </label>
        <label className="field">
          Keyword
          <select value={kw} onChange={e => setKw(e.target.value)}>
            <option value="">Any keyword</option>
            {allKeywords.map(k => (
              <option key={k} value={k}>
                {k}
              </option>
            ))}
          </select>
        </label>
        <label className="field">
          Sort by
          <select value={sort} onChange={e => setSort(e.target.value)}>
            <option value="tier">Tier</option>
            <option value="name">Name</option>
            <option value="rarity">Rarity</option>
            <option value="attack">Damage</option>
            <option value="health">Health</option>
          </select>
        </label>
        <label className="check">
          <input type="checkbox" checked={pool === 'pool'} onChange={e => setPool(e.target.checked ? 'pool' : 'all')} />
          Current pools only
        </label>
        <label className="check">
          <input type="checkbox" checked={golden} onChange={e => setGolden(e.target.checked)} />
          Show golden
        </label>
      </div>
      {!idx ? (
        <p className="loading">Loading units…</p>
      ) : (
        <>
          <p className="result-count">
            {list.length} of {idx.units.length} units
            {dealer && (
              <>
                {' '}from <Link to={`/dealers/${dealer}`}>{dealerName(idx, dealer)}</Link>
              </>
            )}
          </p>
          {list.length === 0 ? (
            <div className="empty">No units match these filters. Clear the search or pick “All” in a filter.</div>
          ) : (
            <div className="grid">
              {list.slice(0, limit).map(u => (
                <UnitTile key={u.id} u={u} golden={golden} onOpen={setCard} />
              ))}
            </div>
          )}
          {list.length > limit && (
            <p style={{ marginTop: '1.25rem' }}>
              <button className="chip" onClick={() => setLimit(l => l + PAGE * 2)}>
                Show more ({list.length - limit} left)
              </button>
            </p>
          )}
        </>
      )}
      {open && idx && (
        <Drawer onClose={() => setCard(null)} label={open.name}>
          <UnitDetail u={open} idx={idx} />
        </Drawer>
      )}
    </>
  )
}
