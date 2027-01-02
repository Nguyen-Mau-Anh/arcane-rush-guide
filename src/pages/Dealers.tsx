import { useEffect, useMemo, useRef, useState } from 'react'
import { Link, NavLink, useParams } from 'react-router-dom'
import { Drawer, HeroDetail, Img, NO_ART, RelicDetail, SpellDetail, UnitDetail } from '../components/Details'
import { Markdown } from '../components/Markdown'
import { MenuButton } from '../components/Menu'
import { headingsOf, loadDoc } from '../lib/content'
import { rarityKey, rarityLabel } from '../lib/data'
import { useAsync, useDocumentTitle, useIndexes } from '../lib/hooks'
import { HeroTable } from './Heroes'
import { RelicTable } from './Relics'
import { useCardParam, UnitTile } from './Units'
import { Toc } from './Guides'
import { DealerCombosView, DealerMatchupsView } from '../components/ComboViews'
import { loadDealerCombos, loadDealerMatchups } from '../lib/combos'

export function DealerIndex() {
  useDocumentTitle('Dealers')
  const idx = useIndexes()
  return (
    <>
      <div className="page-head">
        <h1>Dealers</h1>
        <p>
          A dealer is a shopkeeper tied to one faction. You bring seven faction dealers plus the neutral one; each run, three of your seven are
          drawn at random and only their units (plus neutrals) appear in your shop.
        </p>
      </div>
      {!idx ? (
        <p className="loading">Loading dealers…</p>
      ) : (
        <div className="dealer-hand" style={{ gridTemplateColumns: 'repeat(auto-fill, minmax(10rem, 1fr))' }}>
          {idx.dealers.map(d => (
            <Link key={d.route} to={`/dealers/${d.route}`} className="dealer-card">
              <Img src={d.image} alt="" />
              <span>
                {d.name}
                <small>
                  {d.faction} · {idx.units.filter(u => u.dealer === d.route).length} units · {idx.heroes.filter(h => h.dealer === d.route).length} heroes
                </small>
              </span>
            </Link>
          ))}
        </div>
      )}
    </>
  )
}

const TABS = [
  { key: '', label: 'Strategy' },
  { key: 'combos', label: 'Combos' },
  { key: 'matchups', label: 'Matchups' },
  { key: 'units', label: 'Units' },
  { key: 'heroes', label: 'Heroes' },
  { key: 'relics', label: 'Relics' },
  { key: 'spells', label: 'Spells' },
]

/** Frozen at the top once you scroll past it. On small screens it then also holds the menu button, because the top bar is gone. */
function DealerTabs({ route, name }: { route: string; name: string }) {
  const above = useRef<HTMLDivElement>(null)
  const [stuck, setStuck] = useState(false)
  useEffect(() => {
    const el = above.current
    if (!el) return
    const seen = new IntersectionObserver(([e]) => e && setStuck(!e.isIntersecting && e.boundingClientRect.top < 1))
    seen.observe(el)
    return () => seen.disconnect()
  }, [])
  return (
    <>
      <div ref={above} className="tabs-mark" />
      <nav className="tabs" aria-label={`${name} sections`}>
        {stuck && <MenuButton className="tabs-menu" />}
        {TABS.map(t => (
          <NavLink key={t.key} to={`/dealers/${route}${t.key ? `/${t.key}` : ''}`} end className={({ isActive }) => (isActive ? 'active' : '')}>
            {t.label}
          </NavLink>
        ))}
      </nav>
    </>
  )
}

export function DealerPage() {
  const { route = '', tab = '' } = useParams()
  const idx = useIndexes()
  const doc = useAsync(() => loadDoc(`dealers/${route}`), [route])
  const d = idx?.dealerByRoute.get(route)
  const combos = useAsync(() => loadDealerCombos(route), [route])
  const matchups = useAsync(() => loadDealerMatchups(route), [route])
  useDocumentTitle(d ? `${d.name} (${d.faction})` : 'Dealer')
  const [cardId, setCard] = useCardParam()
  const [heroId, setHero] = useCardParam('hero')
  const [relicId, setRelic] = useCardParam('relic')
  const [spellId, setSpell] = useCardParam('spell')

  const units = useMemo(() => idx?.units.filter(u => u.dealer === route) ?? [], [idx, route])
  const heroes = useMemo(() => idx?.heroes.filter(h => h.dealer === route) ?? [], [idx, route])
  const relics = useMemo(() => idx?.relics.filter(r => r.dealer === route) ?? [], [idx, route])
  const spells = useMemo(() => {
    if (!idx || !d) return []
    const ids = new Set(d.spellIds ?? [])
    return idx.spells.filter(s => s.dealer === route || ids.has(s.id))
  }, [idx, d, route])

  if (!idx) return <p className="loading">Loading…</p>
  if (!d)
    return (
      <div className="empty">
        There’s no dealer called “{route}”. <Link to="/dealers">See all dealers</Link>.
      </div>
    )

  const byTier = [1, 2, 3, 4, 5, 6, 7].map(t => ({ t, xs: units.filter(u => u.tier === t) })).filter(g => g.xs.length)
  const unit = cardId ? idx.unitById.get(cardId) : null
  const hero = heroId ? idx.heroById.get(heroId) : null
  const relic = relicId ? idx.relicById.get(relicId) : null
  const spell = spellId ? idx.spells.find(s => s.id === spellId) : null

  return (
    <>
      <div className="crumbs">
        <Link to="/dealers">Dealers</Link> / {d.name}
      </div>
      <header className="dealer-head">
        <Img src={d.image} alt={`${d.name} portrait`} />
        <div>
          <h1>{d.name}</h1>
          <div className="faction-line">
            <Img src={d.raceIcon} alt="" />
            <span>
              {d.neutral ? 'Neutral dealer — always in your shop' : `${d.faction} faction dealer`}
            </span>
          </div>
          <div className="stats-line" style={{ marginTop: '0.75rem' }}>
            <span>
              <b>{units.length}</b>unit cards
            </span>
            <span>
              <b>{heroes.length}</b>heroes
            </span>
            <span>
              <b>{relics.length}</b>relics
            </span>
            {spells.length > 0 && (
              <span>
                <b>{spells.length}</b>spells
              </span>
            )}
          </div>
        </div>
      </header>
      <DealerTabs route={route} name={d.name} />

      {tab === '' &&
        (doc ? (
          <div className="sheet-layout">
            <article>
              {doc.summary && (
                <div className="sheet" style={{ marginBottom: '1rem' }}>
                  <p className="lead">{doc.summary}</p>
                </div>
              )}
              <Markdown source={doc.body} />
            </article>
            <Toc headings={headingsOf(doc.body)} />
          </div>
        ) : (
          <div className="empty">The strategy guide for {d.name} is still being written. The Units, Heroes and Relics tabs already have the full data.</div>
        ))}

      {tab === 'combos' &&
        (combos ? <DealerCombosView data={combos} idx={idx} /> : <div className="empty">The combo analysis for {d.name} is still being written.</div>)}
      {tab === 'matchups' &&
        (matchups ? <DealerMatchupsView data={matchups} idx={idx} /> : <div className="empty">The matchup analysis for {d.name} is still being written.</div>)}

      {tab === 'units' &&
        byTier.map(g => (
          <section key={g.t} className="tier-group">
            <h3>
              Tier {g.t} <span className="muted" style={{ fontFamily: 'var(--font-ui)', fontSize: '1rem' }}>{g.xs.length} cards</span>
            </h3>
            <div className="grid">
              {g.xs
                .sort((a, b) => a.name.localeCompare(b.name))
                .map(u => (
                  <UnitTile key={u.id} u={u} onOpen={setCard} />
                ))}
            </div>
          </section>
        ))}
      {tab === 'heroes' && (heroes.length ? <HeroTable heroes={heroes} idx={idx} onOpen={setHero} showDealer={false} /> : <div className="empty">This dealer has no heroes.</div>)}
      {tab === 'relics' && (relics.length ? <RelicTable relics={relics} idx={idx} onOpen={setRelic} showDealer={false} /> : <div className="empty">This dealer has no relics.</div>)}
      {tab === 'spells' &&
        (spells.length ? (
          <div className="grid">
            {spells.map(s => (
              <button key={s.id} type="button" className={`tile rarity-${rarityKey(s.rarity)}`} onClick={() => setSpell(s.id)}>
                <Img src={s.image} alt="" fallback={NO_ART} />
                <span className="tile-name">{s.name}</span>
                <span className="tile-meta">{rarityLabel(s.rarity)}</span>
              </button>
            ))}
          </div>
        ) : (
          <div className="empty">No spells are tied to this dealer in the data. Dealer spells rotate by season — see <Link to="/seasons">Seasons</Link>.</div>
        ))}

      {unit && (
        <Drawer onClose={() => setCard(null)} label={unit.name}>
          <UnitDetail u={unit} idx={idx} />
        </Drawer>
      )}
      {hero && (
        <Drawer onClose={() => setHero(null)} label={hero.name}>
          <HeroDetail h={hero} idx={idx} />
        </Drawer>
      )}
      {relic && (
        <Drawer onClose={() => setRelic(null)} label={relic.name}>
          <RelicDetail r={relic} idx={idx} />
        </Drawer>
      )}
      {spell && (
        <Drawer onClose={() => setSpell(null)} label={spell.name}>
          <SpellDetail s={spell} idx={idx} />
        </Drawer>
      )}
    </>
  )
}
