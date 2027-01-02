import { useEffect, useRef, useState, type ReactNode } from 'react'
import { NavLink, Link, useLocation, useNavigate } from 'react-router-dom'
import { loadDealers, type Dealer } from '../lib/data'
import { useAsync } from '../lib/hooks'
import { BackToTop } from './BackToTop'
import { RefPreview } from './RefPreview'

const REFERENCE = [
  { to: '/units', label: 'Units' },
  { to: '/heroes', label: 'Heroes' },
  { to: '/relics', label: 'Relics' },
  { to: '/spells', label: 'Spells' },
  { to: '/items', label: 'Treasures & tokens' },
  { to: '/keywords', label: 'Keywords' },
]
const LEARN = [
  { to: '/my-builds', label: 'My builds' },
  { to: '/guides', label: 'Strategy guides' },
  { to: '/combos', label: 'Combos' },
  { to: '/matchups', label: 'Matchups' },
  { to: '/rules', label: 'Official rules & guides' },
  { to: '/seasons', label: 'Seasons & rotations' },
  { to: '/changes', label: 'What changed' },
  { to: '/packs', label: 'Card packs' },
  { to: '/videos', label: 'Gameplay videos' },
  { to: '/about', label: 'About & sources' },
]

function SearchBox({ onDone }: { onDone?: () => void }) {
  const nav = useNavigate()
  const [q, setQ] = useState('')
  return (
    <form
      className="rail-search"
      role="search"
      onSubmit={e => {
        e.preventDefault()
        if (q.trim()) {
          nav(`/search?q=${encodeURIComponent(q.trim())}`)
          onDone?.()
        }
      }}
    >
      <label className="visually-hidden" htmlFor="global-search">
        Search units, heroes, relics, spells and keywords
      </label>
      <input
        id="global-search"
        className="input"
        style={{ width: '100%', minWidth: 0 }}
        type="search"
        placeholder="Search cards, heroes, relics…"
        value={q}
        onChange={e => setQ(e.target.value)}
      />
    </form>
  )
}

export function Layout({ children }: { children: ReactNode }) {
  const dealers = useAsync<Dealer[]>(loadDealers) ?? []
  const [open, setOpen] = useState(false)
  const loc = useLocation()
  const lastDealer = useRef<string>(undefined)
  useEffect(() => {
    setOpen(false)
    const dealer = /^\/dealers\/([^/]+)/.exec(loc.pathname)?.[1]
    const sameDealer = !!dealer && dealer === lastDealer.current
    lastDealer.current = dealer
    if (loc.hash) return
    // switching tabs from further down: start at the new tab's content, with the tabs still frozen, not at the page top
    const head = sameDealer ? document.querySelector('.dealer-head') : null
    const tabsAt = head ? head.getBoundingClientRect().bottom + window.scrollY + parseFloat(getComputedStyle(head).marginBottom) : 0
    window.scrollTo(0, Math.min(window.scrollY, tabsAt))
  }, [loc.pathname])
  useEffect(() => {
    if (loc.hash) document.getElementById(decodeURIComponent(loc.hash.slice(1)))?.scrollIntoView()
  }, [loc.hash, loc.pathname])

  const factions = dealers.filter(d => !d.neutral)
  const neutral = dealers.filter(d => d.neutral)
  const close = () => setOpen(false)

  return (
    <div className={`shell${open ? ' nav-open' : ''}`}>
      <a className="skip-link" href="#main">
        Skip to content
      </a>
      <header className="topbar">
        <button type="button" className="menu-btn" aria-label="Menu" aria-expanded={open} aria-controls="rail" onClick={() => setOpen(o => !o)}>
          <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" strokeWidth="2.25" strokeLinecap="round" aria-hidden="true">
            <path d="M4 7h16M4 12h16M4 17h16" />
          </svg>
        </button>
        <Link to="/" className="brand">
          <span className="brand-name">Arcane Rush Field Guide</span>
        </Link>
      </header>
      {open && <div className="scrim" onClick={close} />}
      <nav className="rail" id="rail" aria-label="Site">
        <Link to="/" className="brand" onClick={close}>
          <span className="brand-name">Arcane Rush Field Guide</span>
          <span className="brand-sub">Unofficial guide to ARCANE RUSH: Auto Battler</span>
        </Link>
        <SearchBox onDone={close} />
        <h2>Learn</h2>
        <ul>
          {LEARN.map(l => (
            <li key={l.to}>
              <NavLink to={l.to}>{l.label}</NavLink>
            </li>
          ))}
        </ul>
        <h2>Look up</h2>
        <ul>
          {REFERENCE.map(l => (
            <li key={l.to}>
              <NavLink to={l.to}>{l.label}</NavLink>
            </li>
          ))}
        </ul>
        <h2>
          <NavLink to="/dealers" style={{ padding: 0, display: 'inline', color: 'inherit', background: 'none', boxShadow: 'none' }}>
            Dealers
          </NavLink>
        </h2>
        <ul>
          {[...neutral, ...factions].map(d => (
            <li key={d.route}>
              <NavLink to={`/dealers/${d.route}`} className="dealer-link">
                <img src={d.image} alt="" loading="lazy" />
                {d.name}
                <small>{d.faction}</small>
              </NavLink>
            </li>
          ))}
        </ul>
      </nav>
      <main className="main" id="main">
        {children}
        <footer className="footer">
          <p>
            Unofficial fan guide. ARCANE RUSH and all card art, names and game text belong to Gear Games. Data is compiled from the{' '}
            <a href="https://wiki.arcanerush.geargames.com" target="_blank" rel="noopener noreferrer">
              official wiki
            </a>{' '}
            and community sources listed on the <Link to="/about">About page</Link>.
          </p>
        </footer>
      </main>
      <BackToTop />
      <RefPreview />
    </div>
  )
}
