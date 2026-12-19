import { Link } from 'react-router-dom'
import { Img } from '../components/Details'
import { listDocs } from '../lib/content'
import { useAsync, useDocumentTitle, useIndexes } from '../lib/hooks'

export default function Home() {
  useDocumentTitle(null)
  const idx = useIndexes()
  const guides = useAsync(() => listDocs('guides'))
  const dealers = idx ? [...idx.dealers.filter(d => d.neutral), ...idx.dealers.filter(d => !d.neutral)] : []
  const families = idx ? new Set(idx.units.map(u => u.family ?? u.name)).size : 0

  return (
    <>
      <section className="home-hero">
        <h1>Know every dealer before you sit at the table.</h1>
        <p>
          A complete, unofficial field guide to ARCANE RUSH: Auto Battler — every unit, hero, relic and spell from all fourteen dealers, with a
          strategy guide for each faction and the habits that win lobbies.
        </p>
        {idx && (
          <div className="stats-line">
            <span>
              <b>{idx.dealers.length}</b>dealers
            </span>
            <span>
              <b>{families}</b>unit cards
            </span>
            <span>
              <b>{idx.units.length}</b>card versions
            </span>
            <span>
              <b>{idx.heroes.length}</b>heroes
            </span>
            <span>
              <b>{idx.relics.length}</b>relics
            </span>
            <span>
              <b>{idx.spells.length}</b>spells
            </span>
          </div>
        )}
        <nav className="dealer-hand" aria-label="Dealers">
          {dealers.map(d => (
            <Link key={d.route} to={`/dealers/${d.route}`} className="dealer-card">
              <Img src={d.image} alt="" />
              <span>
                {d.name}
                <small>{d.faction}</small>
              </span>
            </Link>
          ))}
        </nav>
      </section>

      {guides && guides.length > 0 && (
        <section className="home-section">
          <h2>Start here</h2>
          <ol className="path">
            {guides.slice(0, 6).map(g => (
              <li key={g.path}>
                <Link to={`/guides/${g.slug}`}>
                  <strong>{g.title}</strong>
                  <span>{g.summary}</span>
                </Link>
              </li>
            ))}
          </ol>
          {guides.length > 6 && (
            <p>
              <Link to="/guides">All {guides.length} guides</Link>
            </p>
          )}
        </section>
      )}

      <section className="home-section">
        <h2>Look something up</h2>
        <ul className="index-list">
          <li>
            <Link to="/units">
              <strong>Units</strong>
              <span>Filter by dealer, tier, rarity and keyword; compare normal and golden.</span>
            </Link>
          </li>
          <li>
            <Link to="/heroes">
              <strong>Heroes</strong>
              <span>Every hero ability with community tiers.</span>
            </Link>
          </li>
          <li>
            <Link to="/relics">
              <strong>Relics</strong>
              <span>Each dealer’s relics and what every level does.</span>
            </Link>
          </li>
          <li>
            <Link to="/spells">
              <strong>Spells</strong>
              <span>Dealer spells and when they rotate in.</span>
            </Link>
          </li>
          <li>
            <Link to="/keywords">
              <strong>Keywords</strong>
              <span>Taunt, Avenge, Overwhelm and every other term on a card.</span>
            </Link>
          </li>
          <li>
            <Link to="/rules">
              <strong>Official rules</strong>
              <span>Group Stage, Final Stage, Gauntlet and Clan War from the developer.</span>
            </Link>
          </li>
        </ul>
      </section>
    </>
  )
}
