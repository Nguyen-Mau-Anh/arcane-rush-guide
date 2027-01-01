import { Fragment } from 'react'
import { Link } from 'react-router-dom'
import { Img, NO_ART } from '../components/Details'
import { refHref } from '../lib/content'
import { loadMyBuilds, type BuildCard, type Indexes, type MyBuild } from '../lib/data'
import { useAsync, useDocumentTitle, useIndexes, useQueryState } from '../lib/hooks'

function CardRef({ id, idx }: { id: string; idx: Indexes }) {
  const u = idx.unitById.get(id)
  if (!u) return <>{id}</>
  return (
    <a className="ref ref-unit" data-ref-type="unit" data-ref-name={u.name} data-ref-id={u.id} href={refHref('unit', u.name, u.id)}>
      {u.name}
    </a>
  )
}

/** Plain text with **bold** parts. */
function Rich({ text }: { text: string }) {
  return (
    <>
      {text.split('**').map((t, i) => (
        <Fragment key={i}>{i % 2 ? <strong>{t}</strong> : t}</Fragment>
      ))}
    </>
  )
}

function BuyList({ cards, idx }: { cards: BuildCard[]; idx: Indexes }) {
  return (
    <ul className="buy-list">
      {cards.map(x => (
        <li key={x.id}>
          <Img src={idx.unitById.get(x.id)?.image} fallback={NO_ART} />
          <div>
            <CardRef id={x.id} idx={idx} />
            {x.key && <span className="buy-key">Key card</span>}
            <p>{x.why}</p>
          </div>
        </li>
      ))}
    </ul>
  )
}

function Board({ ids, idx }: { ids: (string | null)[]; idx: Indexes }) {
  return (
    <div className="board-plan">
      {[0, 3].map(start => (
        <div key={start}>
          <div className="board-row-label">{start === 0 ? 'Front row' : 'Back row'}</div>
          <ol className="board-row" start={start + 1}>
            {ids.slice(start, start + 3).map((id, i) =>
              id ? (
                <li key={id} className="seat">
                  <Img src={idx.unitById.get(id)?.image} fallback={NO_ART} />
                  <CardRef id={id} idx={idx} />
                </li>
              ) : (
                <li key={i} className="seat seat-open">
                  Leave empty for summons
                </li>
              ),
            )}
          </ol>
        </div>
      ))}
    </div>
  )
}

function BuildView({ b, rank, idx }: { b: MyBuild; rank: number | null; idx: Indexes }) {
  const dealer = idx.dealerByRoute.get(b.dealer)
  return (
    <article className="sheet build">
      <h2>
        {dealer?.name}: {b.plan}
      </h2>
      <p>
        {b.goal} {rank && <span className="build-rank">Ranked {rank} of 7 with these cards.</span>}
      </p>

      <h3>How it snowballs</h3>
      <ul>
        {b.snowball.map(s => (
          <li key={s}>
            <Rich text={s} />
          </li>
        ))}
      </ul>

      {b.board.length > 0 && (
        <>
          <h3>Final board</h3>
          <Board ids={b.board} idx={idx} />
        </>
      )}

      <h3>What to buy at each shop tier</h3>
      {b.tiers.map(t => (
        <section key={t.tier}>
          <h4>Tier {t.tier}</h4>
          <BuyList cards={t.buys} idx={idx} />
        </section>
      ))}

      {b.extras && (
        <>
          <h3>{b.extras.title}</h3>
          {b.extras.note && <p>{b.extras.note}</p>}
          <BuyList cards={b.extras.cards} idx={idx} />
        </>
      )}

      <h3>Tips</h3>
      <ul>
        {b.tips.map(t => (
          <li key={t}>{t}</li>
        ))}
      </ul>

      {b.relics.length > 0 && (
        <>
          <h3>January relics to take</h3>
          <ul>
            {b.relics.map(r => {
              const relic = idx.relicById.get(r.id)
              return (
                <li key={r.id}>
                  <a className="ref ref-relic" data-ref-type="relic" data-ref-name={relic?.name} data-ref-id={r.id} href={refHref('relic', relic?.name ?? r.id, r.id)}>
                    {relic?.name ?? r.id}
                  </a>
                  : {r.why}
                </li>
              )
            })}
          </ul>
        </>
      )}

      <details className="loadout">
        <summary>All 20 equipped cards</summary>
        <ul className="equipped">
          {b.equipped
            .map(id => idx.unitById.get(id))
            .filter(u => u !== undefined)
            .sort((x, y) => x.tier - y.tier)
            .map(u => (
              <li key={u.id}>
                T{u.tier} <CardRef id={u.id} idx={idx} />
              </li>
            ))}
        </ul>
      </details>
      <p>
        <Link to={`/dealers/${b.dealer}`}>Full {dealer?.name} guide</Link>, which assumes you own every card.
      </p>
    </article>
  )
}

export default function MyBuilds() {
  useDocumentTitle('My builds')
  const idx = useIndexes()
  const data = useAsync(loadMyBuilds)
  const [route, setRoute] = useQueryState('dealer', 'roni')
  if (!idx || !data) return <p className="loading">Loading…</p>
  const at = Math.max(
    0,
    data.builds.findIndex(b => b.dealer === route),
  )
  const build = data.builds[at]
  if (!build) return <p>No builds saved yet.</p>
  const name = (r: string) => idx.dealerByRoute.get(r)?.name ?? r
  return (
    <>
      <div className="page-head">
        <h1>My builds</h1>
        <p>
          A plan for each dealer using only the cards equipped on {data.updated} (Season {data.season}). Dealers are in order, strongest first. The numbers are worked
          out from card text, not tested in real games.
        </p>
      </div>
      <div className="build-tabs" role="group" aria-label="Choose a dealer">
        {data.builds.map(b => (
          <button key={b.dealer} type="button" className="chip" aria-pressed={b === build} onClick={() => setRoute(b.dealer)}>
            <img src={idx.dealerByRoute.get(b.dealer)?.image} alt="" />
            {name(b.dealer)}
          </button>
        ))}
      </div>
      <BuildView key={build.dealer} b={build} rank={build.dealer === 'jingle_jack' ? null : at + 1} idx={idx} />
      <section className="build-pairs">
        <h2>Best pairs</h2>
        <ul>
          {data.pairs.map(p => (
            <li key={p.why}>
              <strong>{p.dealers.map(name).join(' + ')}:</strong> {p.why}
            </li>
          ))}
        </ul>
      </section>
    </>
  )
}
