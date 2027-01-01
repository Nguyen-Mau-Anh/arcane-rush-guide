import { useEffect, useMemo } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Drawer, HeroDetail, Img } from '../components/Details'
import { dealerName, norm, rarityKey, rarityLabel, RARITY_ORDER, type Hero, type Indexes } from '../lib/data'
import { useDocumentTitle, useIndexes, useQueryState } from '../lib/hooks'
import { useCardParam } from './Units'

const TIER_ORDER: Record<string, number> = { S: 0, A: 1, B: 2, C: 3, D: 4 }

export function HeroTable({ heroes, idx, onOpen, showDealer = true }: { heroes: Hero[]; idx: Indexes; onOpen: (id: string) => void; showDealer?: boolean }) {
  return (
    <div className="table-wrap">
      <table className="list-table">
        <thead>
          <tr>
            <th scope="col">Hero</th>
            <th scope="col">Ability</th>
            {showDealer && <th scope="col">Dealer</th>}
            <th scope="col">Community tier</th>
          </tr>
        </thead>
        <tbody>
          {heroes.map(h => (
            <tr key={h.id}>
              <td style={{ minWidth: '13rem' }}>
                <button
                  type="button"
                  onClick={() => onOpen(h.id)}
                  style={{ display: 'flex', gap: '0.6rem', alignItems: 'center', background: 'none', border: 0, padding: 0, cursor: 'pointer', textAlign: 'left' }}
                >
                  <Img src={h.image} className="thumb" />
                  <span>
                    <span className="name">{h.name}</span>
                    <br />
                    <span className="muted" style={{ fontSize: '0.8rem' }}>
                      <span className={`rarity-dot rarity-${rarityKey(h.rarity)}`} />
                      {rarityLabel(h.rarity)}
                    </span>
                  </span>
                </button>
              </td>
              <td>
                <strong>{h.abilityName}</strong> <span className="muted">({h.abilityType}{h.goldCost ? `, ${h.goldCost} coins` : ''})</span>
                <br />
                {h.abilityText}
              </td>
              {showDealer && <td>{dealerName(idx, h.dealer)}</td>}
              <td>{h.community?.tier ? <span className={`tier-badge ctier-${h.community.tier}`}>{h.community.tier}</span> : <span className="muted">—</span>}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export default function Heroes() {
  useDocumentTitle('Heroes')
  const idx = useIndexes()
  const [q, setQ] = useQueryState('q')
  const [dealer, setDealer] = useQueryState('dealer')
  const [rarity, setRarity] = useQueryState('rarity')
  const [type, setType] = useQueryState('type')
  const [sort, setSort] = useQueryState('sort', 'tier')
  const [heroId, setHero] = useCardParam('hero')
  const [params] = useSearchParams()
  const ref = params.get('ref')
  const refId = params.get('id')
  useEffect(() => {
    if (ref && idx) {
      const h = (refId ? idx.heroById.get(refId) : undefined) ?? idx.heroByName.get(ref)
      if (h) setHero(h.id)
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ref, refId, idx])

  const types = useMemo(() => [...new Set(idx?.heroes.map(h => h.abilityType) ?? [])].filter(Boolean).sort(), [idx])
  const list = useMemo(() => {
    if (!idx) return []
    const nq = norm(q)
    return idx.heroes
      .filter(
        h =>
          (!dealer || (dealer === '_none' ? !h.dealer : h.dealer === dealer)) &&
          (!rarity || rarityKey(h.rarity) === rarity) &&
          (!type || h.abilityType === type) &&
          (!nq || norm(`${h.name} ${h.abilityName} ${h.abilityText}`).includes(nq)),
      )
      .sort((a, b) => {
        if (sort === 'name') return a.name.localeCompare(b.name)
        if (sort === 'rarity') return (RARITY_ORDER[rarityKey(b.rarity)] ?? 0) - (RARITY_ORDER[rarityKey(a.rarity)] ?? 0)
        const ta = TIER_ORDER[a.community?.tier ?? ''] ?? 9
        const tb = TIER_ORDER[b.community?.tier ?? ''] ?? 9
        return ta - tb || (b.community?.score ?? 0) - (a.community?.score ?? 0) || a.name.localeCompare(b.name)
      })
  }, [idx, q, dealer, rarity, type, sort])
  const open = heroId && idx ? idx.heroById.get(heroId) : null

  return (
    <>
      <div className="page-head">
        <h1>Heroes</h1>
        <p>Every hero and their ability. Each faction dealer brings its own heroes; community tiers come from player votes on arcanerushed.app.{idx?.heroes.some(h => h.community?.tierStale) && ' There are no votes for the current season yet, so the tiers shown are from before it started.'}</p>
      </div>
      <div className="filters">
        <label className="field">
          Search
          <input type="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Name or ability…" />
        </label>
        <label className="field">
          Dealer
          <select value={dealer} onChange={e => setDealer(e.target.value)}>
            <option value="">All dealers</option>
            {idx?.dealers.filter(d => !d.neutral).map(d => (
              <option key={d.route} value={d.route}>
                {d.name} ({d.faction})
              </option>
            ))}
            <option value="_none">Not tied to a dealer</option>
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
          Ability type
          <select value={type} onChange={e => setType(e.target.value)}>
            <option value="">Any</option>
            {types.map(t => (
              <option key={t}>{t}</option>
            ))}
          </select>
        </label>
        <label className="field">
          Sort by
          <select value={sort} onChange={e => setSort(e.target.value)}>
            <option value="tier">Community tier</option>
            <option value="rarity">Rarity</option>
            <option value="name">Name</option>
          </select>
        </label>
      </div>
      {!idx ? (
        <p className="loading">Loading heroes…</p>
      ) : (
        <>
          <p className="result-count">
            {list.length} of {idx.heroes.length} heroes
          </p>
          {list.length ? <HeroTable heroes={list} idx={idx} onOpen={setHero} /> : <div className="empty">No heroes match. Clear a filter to see more.</div>}
        </>
      )}
      {open && idx && (
        <Drawer onClose={() => setHero(null)} label={open.name}>
          <HeroDetail h={open} idx={idx} />
        </Drawer>
      )}
    </>
  )
}
