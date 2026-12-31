import { useMemo, type ReactNode } from 'react'
import { Markdown } from '../components/Markdown'
import { Link, useSearchParams } from 'react-router-dom'
import { Img, NO_ART } from '../components/Details'
import { REMOVED_VIDEOS, videoId } from '../lib/videos'
import { slugify } from '../lib/content'
import {
  dealerName,
  loadOfficialGuides,
  loadPacks,
  loadRules,
  loadChanges,
  loadSeasons,
  loadVideos,
  norm,
  rarityKey,
  rarityLabel,
  relicText,
  type OfficialGuide,
  type Pack,
  type Video,
} from '../lib/data'
import { useAsync, useDocumentTitle, useIndexes } from '../lib/hooks'

export function Keywords() {
  useDocumentTitle('Keywords')
  const idx = useIndexes()
  const [params, setParams] = useSearchParams()
  const q = params.get('q') ?? ''
  const list = useMemo(() => {
    if (!idx) return []
    const nq = norm(q)
    return [...idx.keywords].filter(k => !nq || norm(`${k.name} ${k.text}`).includes(nq)).sort((a, b) => a.name.localeCompare(b.name))
  }, [idx, q])
  const counts = useMemo(() => {
    const m = new Map<string, number>()
    const canon = (k: string) => (idx?.keywordByName.get(k.toLowerCase())?.name ?? k).toLowerCase()
    idx?.units.forEach(u => u.keywords.forEach(k => m.set(canon(k), (m.get(canon(k)) ?? 0) + 1)))
    return m
  }, [idx])
  return (
    <>
      <div className="page-head">
        <h1>Keywords</h1>
        <p>The rules text shorthand printed on cards. Official definitions from the game wiki; terms marked community come from player tools.</p>
      </div>
      <div className="filters">
        <label className="field">
          Filter
          <input type="search" value={q} onChange={e => setParams(e.target.value ? { q: e.target.value } : {}, { replace: true })} placeholder="Keyword or text…" />
        </label>
      </div>
      {!idx ? (
        <p className="loading">Loading…</p>
      ) : (
        <div style={{ maxWidth: '52rem' }}>
          {list.map(k => (
            <section key={k.name} id={slugify(k.name)} style={{ padding: '1rem 0', borderBottom: '1px solid var(--felt-line)', scrollMarginTop: '4rem' }}>
              <div style={{ display: 'flex', gap: '1rem', alignItems: 'flex-start' }}>
                {k.image && <Img src={k.image} alt="" style={{ width: '3.25rem', flex: 'none' }} />}
                <div>
                  <h2 style={{ fontFamily: 'var(--font-display)', fontSize: 'var(--s2)', margin: 0, color: 'var(--parchment)' }}>
                    {k.name} {k.source === 'community' && <small className="muted" style={{ fontFamily: 'var(--font-ui)', fontSize: '0.8rem' }}>community term</small>}
                    {k.source === 'card-data' && <small className="muted" style={{ fontFamily: 'var(--font-ui)', fontSize: '0.8rem' }}>game term, not an official keyword</small>}
                  </h2>
                  <p style={{ margin: '0.25rem 0', fontFamily: 'var(--font-body)', fontSize: '1.05rem' }}>{k.text}</p>
                  {k.details && k.details.length > 0 && k.details.join(' ') !== k.text && (
                    <ul style={{ margin: '0.25rem 0', paddingLeft: '1.2rem' }}>
                      {k.details.filter(t => t !== k.text).map((t, i) => (
                        <li key={i}>{t}</li>
                      ))}
                    </ul>
                  )}
                  {k.usage?.map((u, i) => (
                    <p key={i} className="muted" style={{ margin: '0.35rem 0' }}>
                      {Array.isArray(u.text) ? u.text.join(' ') : u.text}
                    </p>
                  ))}
                  {(counts.get(k.name.toLowerCase()) ?? 0) > 0 && (
                    <Link to={`/units?kw=${encodeURIComponent((() => { const names = [k.name, ...(k.aliases ?? [])].map(n => n.toLowerCase()); return idx.units.flatMap(u => u.keywords).find(x => names.includes(x.toLowerCase())) ?? k.name })())}`}>
                      See {counts.get(k.name.toLowerCase())} units with {k.name}
                    </Link>
                  )}
                </div>
              </div>
            </section>
          ))}
        </div>
      )}
    </>
  )
}

interface RuleBlock {
  title: string
  topic?: string
  points: string[]
  source?: string
}

export function Rules() {
  useDocumentTitle('Official rules & guides')
  const guides = useAsync<OfficialGuide[]>(loadOfficialGuides)
  const rules = useAsync<Record<string, unknown>>(loadRules)
  const community = (rules?.community as RuleBlock[] | undefined) ?? []
  const order = ['beginner', 'overhaul-faq', 'gauntlet', 'clan-war', 'about', 'code-of-conduct']
  const sorted = [...(guides ?? [])].sort((a, b) => (order.indexOf(a.slug) + 99) % 99 - (order.indexOf(b.slug) + 99) % 99)
  return (
    <>
      <div className="page-head">
        <h1>Official rules & guides</h1>
        <p>The developer’s own guides from the official Arcane Rush wiki, followed by combat rules confirmed by the player community.</p>
      </div>
      {sorted.length > 0 && (
        <nav className="chips" style={{ marginBottom: '1.25rem' }} aria-label="Official guides">
          {sorted.map(g => (
            <a key={g.slug} className="chip" href={`#${g.slug}`}>
              {g.title}
            </a>
          ))}
          {community.length > 0 && <a className="chip" href="#community-rules">Community-confirmed rules</a>}
        </nav>
      )}
      <div style={{ maxWidth: '50rem' }}>
        {!guides ? (
          <p className="loading">Loading…</p>
        ) : (
          sorted.map(g => (
            <article key={g.slug} id={g.slug} style={{ marginBottom: '1.75rem', scrollMarginTop: '4rem' }}>
              <Markdown
                source={[
                  `## ${g.title}`,
                  ...g.sections.flatMap(s => [
                    s.title && s.title !== g.title ? `### ${s.title}` : '',
                    s.image ? `![](${s.image})` : '',
                    s.paragraphs.map(p => (/^(\s*[-•]|\s*\d+\.)\s/.test(p) ? p : `\n${p}\n`)).join('\n'),
                  ]),
                  `\n*Source: [official Arcane Rush wiki](${(g as unknown as { sourceUrl?: string }).sourceUrl ?? 'https://wiki.arcanerush.geargames.com'}) by Gear Games.*`,
                ]
                  .filter(Boolean)
                  .join('\n\n')}
              />
            </article>
          ))
        )}
        {community.length > 0 && (
          <article id="community-rules" style={{ scrollMarginTop: '4rem' }}>
            <Markdown
              source={[
                '## Community-confirmed rules',
                'Mechanics the game does not spell out, confirmed by players and recorded by the Arcane Rushed community tool.',
                ...community.map(r => `### ${r.title}\n\n${r.points.map(p => `- ${p}`).join('\n')}`),
                '*Source: [arcanerushed.app](https://arcanerushed.app) (community).*',
              ].join('\n\n')}
            />
          </article>
        )}
      </div>
    </>
  )
}

function fmtDate(v: unknown): string {
  if (typeof v === 'number') return new Date(v * (v < 1e12 ? 1000 : 1)).toLocaleDateString(undefined, { year: 'numeric', month: 'short', day: 'numeric' })
  if (typeof v === 'string' && /^\d{4}-\d{2}-\d{2}/.test(v)) return new Date(v).toLocaleDateString(undefined, { year: 'numeric', month: 'short', day: 'numeric' })
  return String(v ?? '')
}

interface Rotation {
  id: string
  name?: string
  month?: string
  week?: number | null
  start: string
  end: string
  spellIds?: string[]
  dealers?: Record<string, string[]>
}
interface SeasonData {
  months: { month: string; name: string; seasonNumber: number; start: string; end: string }[]
  relicRotations: Rotation[]
  spellRotations: Rotation[]
  notes?: string[]
}

export function Seasons() {
  useDocumentTitle('Seasons & rotations')
  const data = useAsync<unknown>(loadSeasons) as SeasonData | null
  const idx = useIndexes()
  const now = Date.now()
  const isLive = (r: { start: string; end: string }) => Date.parse(r.start) <= now && now < Date.parse(r.end)
  const spellName = (id: string) => idx?.spells.find(s => s.id === id)?.name ?? id
  const relicName = (id: string) => {
    const base = id.replace(/_lvl\d+$/, '')
    return idx?.relicById.get(base)?.name ?? idx?.relics.find(r => r.levels.some(l => l.id === id))?.name ?? id
  }
  if (!data || !idx) return <p className="loading">Loading…</p>
  const months = [...data.months].reverse()
  return (
    <>
      <div className="page-head">
        <h1>Seasons & rotations</h1>
        <p>Seasons last about a month. Each season swaps which relics every dealer offers, and the dealer-spell pool changes every week or so. Dates are in your time zone.</p>
      </div>
      <div style={{ maxWidth: '70rem' }}>
        {months.map(m => {
          const relic = data.relicRotations.find(r => r.month === m.month)
          const spells = data.spellRotations.filter(r => r.month === m.month)
          const live = isLive(m)
          return (
            <section key={m.month} className="tier-group" style={{ borderTop: '1px solid var(--felt-line)', paddingTop: '1rem' }}>
              <h3>
                Season {m.seasonNumber}: {m.name}{' '}
                {live && <span className="tier-badge ctier-S">Live now</span>}{' '}
                <span className="muted" style={{ fontFamily: 'var(--font-ui)', fontSize: '0.95rem' }}>
                  {fmtDate(m.start)} to {fmtDate(m.end)}
                </span>
              </h3>
              {relic?.dealers && (
                <div className="table-wrap">
                  <table className="list-table">
                    <thead>
                      <tr>
                        <th scope="col">Dealer</th>
                        <th scope="col">Relics this season</th>
                      </tr>
                    </thead>
                    <tbody>
                      {Object.entries(relic.dealers).map(([d, ids]) => (
                        <tr key={d}>
                          <td>
                            <Link to={`/dealers/${d}/relics`}>{dealerName(idx, d)}</Link>
                          </td>
                          <td>
                            {ids.map((id, i) => (
                              <span key={id}>
                                {i > 0 && ', '}
                                <Link to={`/relics?ref=${encodeURIComponent(relicName(id))}`}>{relicName(id)}</Link>
                              </span>
                            ))}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
              {spells.map(r => (
                <p key={r.id} style={{ margin: '0.6rem 0' }}>
                  <strong style={{ color: isLive(r) ? 'var(--brass-bright)' : 'var(--parchment)' }}>
                    Spells{r.week ? `, week ${r.week}` : ''} ({fmtDate(r.start)} to {fmtDate(r.end)}){isLive(r) ? ', live now' : ''}:
                  </strong>{' '}
                  {(r.spellIds ?? []).map((id, i) => (
                    <span key={id}>
                      {i > 0 && ', '}
                      <Link to={`/spells?spell=${id}`}>{spellName(id)}</Link>
                    </span>
                  ))}
                </p>
              ))}
            </section>
          )
        })}
        {data.notes && data.notes.length > 0 && (
          <div className="muted" style={{ fontSize: '0.88rem', marginTop: '2rem' }}>
            <strong>How these dates were worked out</strong>
            <ul>
              {data.notes.map((n, i) => (
                <li key={i}>{n}</li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </>
  )
}

export function Packs() {
  useDocumentTitle('Card packs')
  const packs = useAsync<Pack[]>(loadPacks)
  const idx = useIndexes()
  return (
    <>
      <div className="page-head">
        <h1>Card packs</h1>
        <p>Themed packs and the unit cards each one contains.</p>
      </div>
      {!packs || !idx ? (
        <p className="loading">Loading…</p>
      ) : (
        packs.map(p => {
          const name = (p.name ?? p.packName) as string
          const cards = p.cardIds.map(id => idx.unitById.get(id) ?? idx.unitById.get(id.replace(/_Gold$/, ''))).filter(Boolean)
          return (
            <section key={name} className="tier-group" id={slugify(name)}>
              <h3 style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
                <Img src={(p.icon as string) ?? null} alt="" style={{ width: '3rem' }} />
                {name}
                {p.active ? <span className="tier-badge ctier-S">Active</span> : null}
                <span className="muted" style={{ fontFamily: 'var(--font-ui)', fontSize: '1rem' }}>{cards.length} cards</span>
              </h3>
              <div className="grid" style={{ gridTemplateColumns: 'repeat(auto-fill, minmax(8rem, 1fr))' }}>
                {cards.map(u => (
                  <Link key={u!.id} to={`/units?card=${u!.id}`} className={`tile rarity-${rarityKey(u!.rarity)}`}>
                    <Img src={u!.image} alt="" fallback={NO_ART} />
                    <span className="tile-name">{u!.name}</span>
                    <span className="tile-meta">
                      {rarityLabel(u!.rarity)} · {dealerName(idx, u!.dealer)}
                    </span>
                  </Link>
                ))}
              </div>
            </section>
          )
        })
      )}
    </>
  )
}

export function Videos() {
  useDocumentTitle('Gameplay videos')
  const videos = useAsync<Video[]>(loadVideos)
  const sorted = useMemo(() => (videos ?? []).filter(v => !REMOVED_VIDEOS.has(videoId(v))).sort((a, b) => String(b.date ?? '').localeCompare(String(a.date ?? ''))), [videos])
  return (
    <>
      <div className="page-head">
        <h1>Gameplay videos</h1>
        <p>Community gameplay videos collected by the official wiki, newest first. Watching a strong player draft is the fastest way to learn a faction.</p>
      </div>
      {!videos ? (
        <p className="loading">Loading…</p>
      ) : (
        <div className="video-grid">
          {sorted.map((v, i) => (
            <a key={i} className="video" href={v.url} target="_blank" rel="noopener noreferrer">
              <Img src={`https://i.ytimg.com/vi/${videoId(v)}/hqdefault.jpg`} fallback="Thumbnail unavailable" />
              <strong>{v.title}</strong>
              <span>
                {v.channel} {v.date ? `· ${fmtDate(v.date)}` : ''}
              </span>
            </a>
          ))}
        </div>
      )}
    </>
  )
}

export function Search() {
  const [params] = useSearchParams()
  const q = params.get('q') ?? ''
  useDocumentTitle(`Search: ${q}`)
  const idx = useIndexes()
  const res = useMemo(() => {
    if (!idx || !q.trim()) return null
    const nq = norm(q)
    const hit = (s: string) => norm(s).includes(nq)
    const seen = new Set<string>()
    const units = idx.units.filter(u => (hit(u.name) || hit(u.effect ?? '')) && !seen.has(u.name) && seen.add(u.name))
    return {
      units: units.slice(0, 60),
      unitsTotal: units.length,
      heroes: idx.heroes.filter(h => hit(`${h.name} ${h.abilityName} ${h.abilityText}`)).slice(0, 40),
      relics: idx.relics.filter(r => hit(`${r.name} ${r.levels.map(l => l.text ?? '').join(' ')}`)).slice(0, 40),
      spells: idx.spells.filter(s => hit(`${s.name} ${s.text ?? ''}`)).slice(0, 40),
      keywords: idx.keywords.filter(k => hit(`${k.name} ${k.text}`)),
      dealers: idx.dealers.filter(d => hit(`${d.name} ${d.faction}`)),
    }
  }, [idx, q])
  const Section = ({ title, n, children }: { title: string; n: number; children: ReactNode }) =>
    n ? (
      <section className="home-section" style={{ marginTop: '1.75rem' }}>
        <h2>
          {title} <span className="muted" style={{ fontFamily: 'var(--font-ui)', fontSize: '1rem' }}>{n}</span>
        </h2>
        {children}
      </section>
    ) : null
  return (
    <>
      <div className="page-head">
        <h1>Search</h1>
        <p>{q ? `Results for “${q}”` : 'Type in the search box to find units, heroes, relics, spells and keywords.'}</p>
      </div>
      {res && (
        <>
          {Object.values(res).every(v => (Array.isArray(v) ? v.length === 0 : true)) && <div className="empty">Nothing matches “{q}”. Try a shorter word or a keyword like Taunt.</div>}
          <Section title="Dealers" n={res.dealers.length}>
            <ul className="index-list">
              {res.dealers.map(d => (
                <li key={d.route}>
                  <Link to={`/dealers/${d.route}`}>
                    <strong>{d.name}</strong>
                    <span>{d.faction}</span>
                  </Link>
                </li>
              ))}
            </ul>
          </Section>
          <Section title="Units" n={res.unitsTotal}>
            <ul className="index-list">
              {res.units.map(u => (
                <li key={u.id}>
                  <Link to={`/units?card=${u.id}`}>
                    <strong>{u.name}</strong>
                    <span>
                      Tier {u.tier} · {dealerName(idx, u.dealer)} · {u.effect ?? ''}
                    </span>
                  </Link>
                </li>
              ))}
            </ul>
            {res.unitsTotal > res.units.length && (
              <p>
                <Link to={`/units?q=${encodeURIComponent(q)}`}>See all {res.unitsTotal} unit matches</Link>
              </p>
            )}
          </Section>
          <Section title="Heroes" n={res.heroes.length}>
            <ul className="index-list">
              {res.heroes.map(h => (
                <li key={h.id}>
                  <Link to={`/heroes?hero=${h.id}`}>
                    <strong>{h.name}</strong>
                    <span>
                      {h.abilityName}: {h.abilityText}
                    </span>
                  </Link>
                </li>
              ))}
            </ul>
          </Section>
          <Section title="Relics" n={res.relics.length}>
            <ul className="index-list">
              {res.relics.map(r => (
                <li key={r.id}>
                  <Link to={`/relics?relic=${r.id}`}>
                    <strong>{r.name}</strong>
                    <span>{relicText(r)}</span>
                  </Link>
                </li>
              ))}
            </ul>
          </Section>
          <Section title="Spells" n={res.spells.length}>
            <ul className="index-list">
              {res.spells.map(s => (
                <li key={s.id}>
                  <Link to={`/spells?spell=${s.id}`}>
                    <strong>{s.name}</strong>
                    <span>{s.text ?? rarityLabel(s.rarity)}</span>
                  </Link>
                </li>
              ))}
            </ul>
          </Section>
          <Section title="Keywords" n={res.keywords.length}>
            <ul className="index-list">
              {res.keywords.map(k => (
                <li key={k.name}>
                  <Link to={`/keywords#${slugify(k.name)}`}>
                    <strong>{k.name}</strong>
                    <span>{k.text}</span>
                  </Link>
                </li>
              ))}
            </ul>
          </Section>
        </>
      )}
    </>
  )
}

export function NotFound() {
  useDocumentTitle('Page not found')
  return (
    <div className="page-head">
      <h1>No such page</h1>
      <p>
        That link doesn’t lead anywhere in this guide. Go to the <Link to="/">front page</Link> or search from the menu.
      </p>
    </div>
  )
}

interface ChangeSet {
  id: string
  from: string
  to: string
  summary: Record<string, Record<string, number>>
  changes: { entity: string; id: string; name: string; dealer: string | null; kind: string; fields: Record<string, [unknown, unknown]> }[]
}
const KIND_LABEL: Record<string, string> = { added: 'New', removed: 'Removed', rework: 'Reworked', buff: 'Buffed', nerf: 'Nerfed', rotation: 'Rotation', changed: 'Changed' }
const ENTITY_PATH: Record<string, (c: ChangeSet['changes'][number]) => string> = {
  unit: c => `/units?card=${c.id}`,
  hero: c => `/heroes?hero=${c.id}`,
  relic: c => `/relics?relic=${c.id}`,
  spell: c => `/spells?spell=${c.id}`,
  dealer: c => `/dealers/${c.id}`,
  keyword: c => `/keywords#${slugify(c.name)}`,
}
const showVal = (v: unknown) => (Array.isArray(v) ? v.filter(x => x != null).join('; ') || '—' : v == null ? '—' : String(v))

export function Changes() {
  useDocumentTitle('What changed')
  const sets = useAsync(loadChanges) as ChangeSet[] | null
  const idx = useIndexes()
  return (
    <>
      <div className="page-head">
        <h1>What changed</h1>
        <p>Every time this guide pulls fresh data from the game wiki, the differences are recorded here: new cards, buffs, nerfs and reworks.</p>
      </div>
      {!sets ? (
        <p className="loading">Loading…</p>
      ) : sets.length === 0 ? (
        <div className="empty">No updates recorded yet. Changes appear here after the next data refresh.</div>
      ) : (
        sets.map(s => (
          <section key={s.id} className="tier-group" style={{ maxWidth: '64rem' }}>
            <h3>Update of {fmtDate(s.to)}</h3>
            {['added', 'removed', 'rework', 'buff', 'nerf', 'changed', 'rotation'].map(kind => {
              const rows = s.changes.filter(c => c.kind === kind)
              if (!rows.length) return null
              return (
                <details key={kind} open={kind !== 'rotation' && kind !== 'changed' && rows.length < 60} style={{ margin: '0.5rem 0' }}>
                  <summary style={{ cursor: 'pointer', color: 'var(--brass-bright)', fontWeight: 700 }}>
                    {KIND_LABEL[kind] ?? kind} ({rows.length})
                  </summary>
                  <ul style={{ marginTop: '0.4rem' }}>
                    {rows.map(c => (
                      <li key={`${c.entity}-${c.id}`} style={{ margin: '0.25rem 0' }}>
                        <span className="muted">{c.entity}</span>{' '}
                        {ENTITY_PATH[c.entity] && kind !== 'removed' ? <Link to={ENTITY_PATH[c.entity](c)}>{c.name}</Link> : <strong>{c.name}</strong>}
                        {c.dealer && <span className="muted"> ({dealerName(idx, c.dealer)})</span>}
                        {Object.entries(c.fields).map(([f, [o, n]]) => (
                          <div key={f} className="muted" style={{ fontSize: '0.88rem', marginLeft: '1rem' }}>
                            {f}: {showVal(o)} → <span style={{ color: 'var(--on-felt)' }}>{showVal(n)}</span>
                          </div>
                        ))}
                      </li>
                    ))}
                  </ul>
                </details>
              )
            })}
          </section>
        ))
      )}
    </>
  )
}
