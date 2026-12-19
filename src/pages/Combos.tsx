import { useMemo } from 'react'
import { Link } from 'react-router-dom'
import { ComboCard, scoreLabel, VERDICT_CLASS } from '../components/ComboViews'
import { Img } from '../components/Details'
import { CATEGORY_LABEL, CATEGORY_ORDER, loadAllCombos, loadAllMatchups, RATING_ORDER } from '../lib/combos'
import { dealerName, norm } from '../lib/data'
import { useAsync, useDocumentTitle, useIndexes, useQueryState } from '../lib/hooks'

export function CombosPage() {
  useDocumentTitle('Combos')
  const idx = useIndexes()
  const all = useAsync(loadAllCombos)
  const [q, setQ] = useQueryState('q')
  const [dealer, setDealer] = useQueryState('dealer')
  const [cat, setCat] = useQueryState('cat')
  const [rating, setRating] = useQueryState('rating')
  const list = useMemo(() => {
    if (!all) return []
    const nq = norm(q)
    return all
      .flatMap(d => d.combos.map(c => ({ ...c, dealer: d.dealer })))
      .filter(
        c =>
          (!dealer || c.dealer === dealer) &&
          (!cat || c.category === cat) &&
          (!rating || c.rating === rating) &&
          (!nq || norm(`${c.name} ${c.pieces.map(p => p.name).join(' ')} ${c.howItWorks.join(' ')}`).includes(nq)),
      )
      .sort((a, b) => (RATING_ORDER[a.rating] ?? 9) - (RATING_ORDER[b.rating] ?? 9) || a.name.localeCompare(b.name))
  }, [all, q, dealer, cat, rating])
  const shown = list.slice(0, 150)
  return (
    <>
      <div className="page-head">
        <h1>Combos</h1>
        <p>
          Every verified combo across all dealers: engines, two-card synergies, hero, relic and spell combos, economy loops and golden breakpoints. Each one was
          checked against the exact card text. Search a card name to find everything it combos with.
        </p>
      </div>
      <div className="filters">
        <label className="field">
          Search
          <input type="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Card, hero, relic or idea…" />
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
          Kind
          <select value={cat} onChange={e => setCat(e.target.value)}>
            <option value="">All kinds</option>
            {CATEGORY_ORDER.map(c => (
              <option key={c} value={c}>
                {CATEGORY_LABEL[c]}
              </option>
            ))}
          </select>
        </label>
        <label className="field">
          Rating
          <select value={rating} onChange={e => setRating(e.target.value)}>
            <option value="">Any</option>
            {['S', 'A', 'B', 'C'].map(r => (
              <option key={r}>{r}</option>
            ))}
          </select>
        </label>
      </div>
      {!all || !idx ? (
        <p className="loading">Loading combos…</p>
      ) : all.length === 0 ? (
        <div className="empty">The combo analysis is still being written. Check back after the next update.</div>
      ) : (
        <>
          <p className="result-count">
            {list.length} combos{list.length > shown.length ? `, showing the top ${shown.length} — narrow the filters to see the rest` : ''}
          </p>
          <div className="combo-grid">
            {shown.map(c => (
              <ComboCard key={`${c.dealer}-${c.id}`} c={c} idx={idx} showDealer />
            ))}
          </div>
        </>
      )}
    </>
  )
}

export function MatchupsPage() {
  useDocumentTitle('Matchups')
  const idx = useIndexes()
  const all = useAsync(loadAllMatchups)
  if (!idx || !all) return <p className="loading">Loading…</p>
  const order = [...idx.dealers.filter(d => !d.neutral), ...idx.dealers.filter(d => d.neutral)].map(d => d.route)
  const byDealer = new Map(all.map(m => [m.dealer, m]))
  const rows = order.filter(r => byDealer.has(r))
  const avg = (r: string) => {
    const vs = byDealer.get(r)?.vs ?? []
    return vs.length ? vs.reduce((s, m) => s + m.score, 0) / vs.length : 0
  }
  return (
    <>
      <div className="page-head">
        <h1>Matchups</h1>
        <p>
          Each row is your dealer, each column the opponent. Green means your row is favored, red means the opponent is. Open a cell to read how to win that
          clash. Sorted by average matchup score.
        </p>
      </div>
      {rows.length === 0 ? (
        <div className="empty">The matchup analysis is still being written.</div>
      ) : (
        <div className="table-wrap">
          <table className="mu-matrix">
            <thead>
              <tr>
                <th scope="col">You \ vs</th>
                {rows.map(c => (
                  <th key={c} scope="col" title={dealerName(idx, c)}>
                    <Img src={idx.dealerByRoute.get(c)?.image} alt={dealerName(idx, c)} />
                  </th>
                ))}
                <th scope="col">Avg</th>
              </tr>
            </thead>
            <tbody>
              {[...rows].sort((a, b) => avg(b) - avg(a)).map(r => (
                <tr key={r}>
                  <th scope="row">
                    <Link to={`/dealers/${r}/matchups`}>{dealerName(idx, r)}</Link>
                  </th>
                  {rows.map(c => {
                    if (c === r) return <td key={c} className="mu-self" />
                    const m = byDealer.get(r)?.vs.find(v => v.opponent === c)
                    if (!m) return <td key={c} />
                    return (
                      <td key={c} className={VERDICT_CLASS(m.score)} title={`${dealerName(idx, r)} vs ${dealerName(idx, c)}: ${scoreLabel(m.score)}`}>
                        <Link to={`/dealers/${r}/matchups#vs-${c}`}>{m.score > 0 ? `+${m.score}` : m.score}</Link>
                      </td>
                    )
                  })}
                  <td className="mu-avg">{avg(r).toFixed(2)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </>
  )
}
