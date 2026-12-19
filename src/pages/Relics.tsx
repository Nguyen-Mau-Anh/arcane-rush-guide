import { useEffect, useMemo } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Drawer, Img, RelicDetail } from '../components/Details'
import { dealerName, norm, relicText, type Indexes, type Relic } from '../lib/data'
import { useDocumentTitle, useIndexes, useQueryState } from '../lib/hooks'
import { useCardParam } from './Units'

export function RelicTable({ relics, idx, onOpen, showDealer = true }: { relics: Relic[]; idx: Indexes; onOpen: (id: string) => void; showDealer?: boolean }) {
  return (
    <div className="table-wrap">
      <table className="list-table">
        <thead>
          <tr>
            <th scope="col">Relic</th>
            <th scope="col">Effect</th>
            {showDealer && <th scope="col">Dealer</th>}
            <th scope="col">Shop tier</th>
          </tr>
        </thead>
        <tbody>
          {relics.map(r => (
            <tr key={r.id}>
              <td style={{ minWidth: '12rem' }}>
                <button
                  type="button"
                  onClick={() => onOpen(r.id)}
                  style={{ display: 'flex', gap: '0.6rem', alignItems: 'center', background: 'none', border: 0, padding: 0, cursor: 'pointer', textAlign: 'left' }}
                >
                  <Img src={r.image} className="thumb" style={{ width: '2.6rem' }} />
                  <span className="name">{r.name}</span>
                </button>
              </td>
              <td>
                {relicText(r)}
                {r.levels.length > 1 && <span className="muted"> ({r.levels.length} levels)</span>}
              </td>
              {showDealer && <td>{dealerName(idx, r.dealer)}</td>}
              <td>{r.shopTier ?? '—'}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export default function Relics() {
  useDocumentTitle('Relics')
  const idx = useIndexes()
  const [q, setQ] = useQueryState('q')
  const [dealer, setDealer] = useQueryState('dealer')
  const [tier, setTier] = useQueryState('tier')
  const [relicId, setRelic] = useCardParam('relic')
  const [params] = useSearchParams()
  const ref = params.get('ref')
  const refId = params.get('id')
  useEffect(() => {
    if (ref && idx) {
      const r = (refId ? idx.relicById.get(refId) : undefined) ?? idx.relicByName.get(ref)
      if (r) setRelic(r.id)
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ref, refId, idx])
  const tiers = useMemo(() => [...new Set(idx?.relics.map(r => r.shopTier).filter(Boolean) as number[])].sort(), [idx])
  const list = useMemo(() => {
    if (!idx) return []
    const nq = norm(q)
    return idx.relics
      .filter(
        r =>
          (!dealer || r.dealer === dealer) &&
          (!tier || String(r.shopTier) === tier) &&
          (!nq || norm(`${r.name} ${r.levels.map(l => l.text ?? '').join(' ')}`).includes(nq)),
      )
      .sort((a, b) => (a.shopTier ?? 9) - (b.shopTier ?? 9) || a.name.localeCompare(b.name))
  }, [idx, q, dealer, tier])
  const open = relicId && idx ? idx.relicById.get(relicId) : null
  return (
    <>
      <div className="page-head">
        <h1>Relics</h1>
        <p>Relics are dealer-specific rewards that bend a run around one effect. Open one to see every level.</p>
      </div>
      <div className="filters">
        <label className="field">
          Search
          <input type="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Name or effect…" />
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
          </select>
        </label>
        {tiers.length > 0 && (
          <label className="field">
            Shop tier
            <select value={tier} onChange={e => setTier(e.target.value)}>
              <option value="">All</option>
              {tiers.map(t => (
                <option key={t} value={t}>
                  Tier {t}
                </option>
              ))}
            </select>
          </label>
        )}
      </div>
      {!idx ? (
        <p className="loading">Loading relics…</p>
      ) : (
        <>
          <p className="result-count">
            {list.length} of {idx.relics.length} relics
          </p>
          {list.length ? <RelicTable relics={list} idx={idx} onOpen={setRelic} /> : <div className="empty">No relics match. Clear a filter to see more.</div>}
        </>
      )}
      {open && idx && (
        <Drawer onClose={() => setRelic(null)} label={open.name}>
          <RelicDetail r={open} idx={idx} />
        </Drawer>
      )}
    </>
  )
}
