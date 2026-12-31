import { Link } from 'react-router-dom'
import { refHref } from '../lib/content'
import { CATEGORY_LABEL, CATEGORY_ORDER, RATING_ORDER, timingText, type Combo, type DealerCombos, type DealerMatchups, type Piece } from '../lib/combos'
import { dealerName, resolveRef, type Indexes } from '../lib/data'
import { BoardPlanner } from './BoardPlanner'
import { Img } from './Details'

const refType = (t: Piece['type']) => (t === 'keyword' ? 'kw' : t)

function pieceImage(idx: Indexes, p: Piece): string | null {
  const t = refType(p.type)
  if (t === 'kw') return null
  const x = resolveRef(idx, t, p.name, p.id) as { image?: string | null } | undefined
  return x?.image ?? null
}

/** Plan lists hold plain names; "Name#Id" pins one record when the name is shared (e.g. "Oni Spirit#Relic_SK_7_1"). */
function namedPiece(type: Piece['type'], s: string): Piece {
  const i = s.indexOf('#')
  return i < 0 ? { type, name: s } : { type, name: s.slice(0, i), id: s.slice(i + 1) }
}

/** A combo piece: thumbnail + typed reference link (hover shows the card via RefPreview). */
export function PieceChip({ p, idx }: { p: Piece; idx: Indexes }) {
  const t = refType(p.type)
  const img = pieceImage(idx, p)
  return (
    <span className="piece">
      {img && <Img src={img} alt="" />}
      <a className={`ref ref-${t}`} data-ref-type={t} data-ref-name={p.name} data-ref-id={p.id} href={refHref(t, p.name, p.id)}>
        {p.name}
      </a>
      {p.role && <small>{p.role}</small>}
    </span>
  )
}

/** Dealer spells only exist in Clan War prep runs and Gauntlet (official wiki: "Spells are used in both Clan War and Gauntlet"). */
export function usesDealerSpell(pieces: Piece[], idx: Indexes): boolean {
  return pieces.some(p => p.type === 'spell' && idx.spells.some(s => s.name === p.name && s.category === 'dealer-spell'))
}

export function ComboCard({ c, idx, showDealer }: { c: Combo & { dealer?: string }; idx: Indexes; showDealer?: boolean }) {
  const modeLocked = usesDealerSpell(c.pieces, idx)
  return (
    <article className={`combo rating-${c.rating}`} id={c.id}>
      <header>
        <span className={`tier-badge ctier-${c.rating}`} title="Rating">
          {c.rating}
        </span>
        <h4>{c.name}</h4>
        <span className="muted combo-cat">
          {CATEGORY_LABEL[c.category] ?? c.category}
          {showDealer && c.dealer ? (
            <>
              {' '}· <Link to={`/dealers/${c.dealer}/combos`}>{dealerName(idx, c.dealer)}</Link>
            </>
          ) : null}
        </span>
      </header>
      {modeLocked && (
        <p className="mode-badge" title="Dealer spells are only drawn in Clan War prep runs and Gauntlet, not in standard runs.">
          Clan War & Gauntlet only
        </p>
      )}
      <div className="pieces">
        {c.pieces.map((p, i) => (
          <PieceChip key={`${p.name}-${i}`} p={p} idx={idx} />
        ))}
      </div>
      <ol className="steps">
        {c.howItWorks.map((s, i) => (
          <li key={i}>{s}</li>
        ))}
      </ol>
      <dl className="facts compact">
        {c.payoff && (
          <>
            <dt>Payoff</dt>
            <dd>{c.payoff}</dd>
          </>
        )}
        {timingText(c.timing) && (
          <>
            <dt>When</dt>
            <dd>{timingText(c.timing)}</dd>
          </>
        )}
        {c.positioning && (
          <>
            <dt>Positioning</dt>
            <dd>{c.positioning}</dd>
          </>
        )}
        {c.counters && c.counters.length > 0 && (
          <>
            <dt>Weak to</dt>
            <dd>{c.counters.join('; ')}</dd>
          </>
        )}
      </dl>
      {c.notes && <p className="muted combo-note">{c.notes}</p>}
    </article>
  )
}

export function DealerCombosView({ data, idx }: { data: DealerCombos; idx: Indexes }) {
  const groups = CATEGORY_ORDER.map(cat => ({
    cat,
    xs: data.combos.filter(c => c.category === cat).sort((a, b) => (RATING_ORDER[a.rating] ?? 9) - (RATING_ORDER[b.rating] ?? 9)),
  })).filter(g => g.xs.length)
  const other = data.combos.filter(c => !CATEGORY_ORDER.includes(c.category))
  if (other.length) groups.push({ cat: 'other', xs: other })
  return (
    <div className="combos-view">
      {data.summary && <p className="lead-felt">{data.summary}</p>}
      <nav className="chips" aria-label="Combo categories" style={{ margin: '0 0 1.25rem' }}>
        {data.gamePlans?.length ? <a className="chip" href="#game-plans">Game plans</a> : null}
        {groups.map(g => (
          <a key={g.cat} className="chip" href={`#cat-${g.cat}`}>
            {CATEGORY_LABEL[g.cat] ?? 'Other'} ({g.xs.length})
          </a>
        ))}
        {data.economy ? <a className="chip" href="#economy">Coin loop</a> : null}
        {data.goldenPriorities?.length ? <a className="chip" href="#golden">Golden priorities</a> : null}
        {data.triggers?.length ? <a className="chip" href="#triggers">Trigger map</a> : null}
      </nav>

      {data.gamePlans && data.gamePlans.length > 0 && (
        <section id="game-plans" className="tier-group">
          <h3>Game plans</h3>
          <div className="plans">
            {data.gamePlans.map(gp => (
              <article key={gp.name} className="plan">
                <h4>{gp.name}</h4>
                {gp.opener && (
                  <p>
                    <strong>Opening:</strong> {gp.opener}
                  </p>
                )}
                {gp.midgame && (
                  <p>
                    <strong>Mid game:</strong> {gp.midgame}
                  </p>
                )}
                {gp.endgame && (
                  <p>
                    <strong>Late game:</strong> {gp.endgame}
                  </p>
                )}
                {gp.keyPieces && gp.keyPieces.length > 0 && (
                  <div className="pieces">
                    {gp.keyPieces.map(n => (
                      <PieceChip key={n} p={{ type: 'unit', name: n }} idx={idx} />
                    ))}
                    {gp.heroes?.map(n => <PieceChip key={n} p={namedPiece('hero', n)} idx={idx} />)}
                    {gp.relics?.map(n => <PieceChip key={n} p={namedPiece('relic', n)} idx={idx} />)}
                  </div>
                )}
                <BoardPlanner plan={gp} dealer={data.dealer} idx={idx} />
                {gp.loadout && gp.loadout.length > 0 && (
                  <details className="loadout">
                    <summary>Recommended loadout ({gp.loadout.length} unit slots)</summary>
                    <table>
                      <thead>
                        <tr>
                          <th scope="col">Equip</th>
                          <th scope="col">Budget option</th>
                          <th scope="col">Why</th>
                        </tr>
                      </thead>
                      <tbody>
                        {gp.loadout.map(l => (
                          <tr key={l.card}>
                            <td>
                              <a className="ref ref-unit" data-ref-type="unit" data-ref-name={l.card} href={refHref('unit', l.card)}>
                                {l.card}
                              </a>
                            </td>
                            <td>
                              {l.budget ? (
                                <a className="ref ref-unit" data-ref-type="unit" data-ref-name={l.budget} href={refHref('unit', l.budget)}>
                                  {l.budget}
                                </a>
                              ) : (
                                '—'
                              )}
                            </td>
                            <td>{l.why}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </details>
                )}
              </article>
            ))}
          </div>
        </section>
      )}

      {groups.map(g => (
        <section key={g.cat} id={`cat-${g.cat}`} className="tier-group">
          <h3>{CATEGORY_LABEL[g.cat] ?? 'Other combos'}</h3>
          <div className="combo-grid">
            {g.xs.map(c => (
              <ComboCard key={c.id} c={c} idx={idx} />
            ))}
          </div>
        </section>
      ))}

      {data.economy && (
        <section id="economy" className="tier-group">
          <h3>Coin loop: making the most gold</h3>
          <div className="plan">
            {data.economy.summary && <p>{data.economy.summary}</p>}
            {data.economy.loop && data.economy.loop.length > 0 && (
              <ol className="steps">
                {data.economy.loop.map((s, i) => (
                  <li key={i}>{s}</li>
                ))}
              </ol>
            )}
            {data.economy.bestCoinCards && data.economy.bestCoinCards.length > 0 && (
              <div className="pieces">
                {data.economy.bestCoinCards.map(n => (
                  <PieceChip key={n} p={{ type: 'unit', name: n }} idx={idx} />
                ))}
              </div>
            )}
            {data.economy.upgradeTiming && (
              <p>
                <strong>Shop upgrades:</strong> {data.economy.upgradeTiming}
              </p>
            )}
            {data.economy.refreshTips && data.economy.refreshTips.length > 0 && (
              <ul>
                {data.economy.refreshTips.map((t, i) => (
                  <li key={i}>{t}</li>
                ))}
              </ul>
            )}
          </div>
        </section>
      )}

      {data.goldenPriorities && data.goldenPriorities.length > 0 && (
        <section id="golden" className="tier-group">
          <h3>What to make golden first</h3>
          <ol className="golden-list">
            {data.goldenPriorities.map(g => (
              <li key={g.name}>
                <PieceChip p={{ type: 'unit', name: g.name }} idx={idx} /> <span>{g.why}</span>
              </li>
            ))}
          </ol>
        </section>
      )}

      {data.triggers && data.triggers.length > 0 && (
        <section id="triggers" className="tier-group">
          <h3>Trigger map</h3>
          <p className="muted">Which cards set off each kind of ability in this pool, and which cards cash it in.</p>
          <div className="table-wrap">
            <table className="list-table">
              <thead>
                <tr>
                  <th scope="col">Trigger</th>
                  <th scope="col">Enablers</th>
                  <th scope="col">Payoffs</th>
                </tr>
              </thead>
              <tbody>
                {data.triggers.map(t => (
                  <tr key={t.trigger}>
                    <td className="name">{t.trigger}</td>
                    <td>
                      {t.enablers.map((n, i) => (
                        <span key={n}>
                          {i > 0 && ', '}
                          <a className="ref ref-unit" data-ref-type="unit" data-ref-name={n} href={refHref('unit', n)}>
                            {n}
                          </a>
                        </span>
                      ))}
                    </td>
                    <td>
                      {t.payoffs.map((n, i) => (
                        <span key={n}>
                          {i > 0 && ', '}
                          <a className="ref ref-unit" data-ref-type="unit" data-ref-name={n} href={refHref('unit', n)}>
                            {n}
                          </a>
                        </span>
                      ))}
                      {t.notes && <div className="muted">{t.notes}</div>}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      )}
    </div>
  )
}

const VERDICT_CLASS = (s: number) => (s >= 2 ? 'mu-pp' : s === 1 ? 'mu-p' : s === 0 ? 'mu-e' : s === -1 ? 'mu-n' : 'mu-nn')
export const scoreLabel = (s: number) => (s >= 2 ? 'Strongly favored' : s === 1 ? 'Favored' : s === 0 ? 'Even' : s === -1 ? 'Unfavored' : 'Hard counter')

export function DealerMatchupsView({ data, idx }: { data: DealerMatchups; idx: Indexes }) {
  const vs = [...data.vs].sort((a, b) => b.score - a.score)
  return (
    <div>
      <p className="lead-felt">
        How {dealerName(idx, data.dealer)} fares against each other dealer’s typical boards, and how to win each clash. Scores run from +2 (you are strongly
        favored) to −2 (hard counter against you).
      </p>
      <div className="mu-list">
        {vs.map(m => (
          <details key={m.opponent} className="mu" id={`vs-${m.opponent}`}>
            <summary>
              <span className={`mu-score ${VERDICT_CLASS(m.score)}`}>{m.score > 0 ? `+${m.score}` : m.score}</span>
              <Img src={idx.dealerByRoute.get(m.opponent)?.image} alt="" className="mu-face" />
              <strong>vs {dealerName(idx, m.opponent)}</strong>
              <span className="muted">{scoreLabel(m.score)}</span>
            </summary>
            <div className="mu-body">
              <p>{m.why}</p>
              {m.howToWin && m.howToWin.length > 0 && (
                <>
                  <h5>How to win</h5>
                  <ol className="steps">
                    {m.howToWin.map((s, i) => (
                      <li key={i}>{s}</li>
                    ))}
                  </ol>
                </>
              )}
              {m.positioning && (
                <p>
                  <strong>Positioning:</strong> {m.positioning}
                </p>
              )}
              {m.threats && m.threats.length > 0 && (
                <p>
                  <strong>Watch out for:</strong> {m.threats.join('; ')}
                </p>
              )}
              {m.tech && m.tech.length > 0 && (
                <p>
                  <strong>Tech picks:</strong> {m.tech.join('; ')}
                </p>
              )}
              <p>
                <Link to={`/dealers/${m.opponent}/matchups#vs-${data.dealer}`}>See it from {dealerName(idx, m.opponent)}’s side</Link>
              </p>
            </div>
          </details>
        ))}
      </div>
      {data.pairings && data.pairings.length > 0 && (
        <section className="tier-group" style={{ marginTop: '2rem' }}>
          <h3>Best partner factions</h3>
          <p className="muted">Each run draws 3 of your 7 faction dealers plus neutrals. These partners add the most when they show up together.</p>
          <div className="combo-grid">
            {data.pairings.map(p => (
              <article key={p.partner} className="combo">
                <header>
                  <span className={`tier-badge ctier-${p.rating}`}>{p.rating}</span>
                  <h4>
                    + <Link to={`/dealers/${p.partner}/combos`}>{dealerName(idx, p.partner)}</Link>
                  </h4>
                </header>
                <p>{p.why}</p>
                {p.crossCombos?.map(cc => (
                  <div key={cc.name} style={{ marginTop: '0.6rem' }}>
                    <strong>{cc.name}</strong>
                    <div className="pieces">
                      {cc.pieces.map((pc, i) => (
                        <PieceChip key={`${pc.name}-${i}`} p={pc} idx={idx} />
                      ))}
                    </div>
                    {Array.isArray(cc.howItWorks) ? (
                      <ol className="steps">
                        {cc.howItWorks.map((s, i) => (
                          <li key={i}>{s}</li>
                        ))}
                      </ol>
                    ) : (
                      <p>{cc.howItWorks}</p>
                    )}
                  </div>
                ))}
              </article>
            ))}
          </div>
        </section>
      )}
    </div>
  )
}

export { VERDICT_CLASS }
