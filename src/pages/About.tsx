import { useDocumentTitle } from '../lib/hooks'

export default function About() {
  useDocumentTitle('About & sources')
  return (
    <>
      <div className="page-head">
        <h1>About this guide</h1>
        <p>Who made it, where the data comes from, and how to keep it current.</p>
      </div>
      <div className="sheet" style={{ maxWidth: '46rem' }}>
        <h2>What this is</h2>
        <p>
          An unofficial, fan-made field guide to <strong>ARCANE RUSH: Auto Battler</strong> (also listed as Arcane Rush: Battlegrounds) by Gear Games. It is
          not affiliated with or endorsed by Gear Games. All game names, card art and card text belong to them.
        </p>
        <h2>Where the data comes from</h2>
        <ul>
          <li>
            <a href="https://wiki.arcanerush.geargames.com" target="_blank" rel="noopener noreferrer">
              Official Arcane Rush wiki
            </a>{' '}
            — units, stats, tiers, rarities, keywords, heroes, relics, spells, rotations, packs, card art and the official guides.
          </li>
          <li>
            <a href="https://arcanerushed.app" target="_blank" rel="noopener noreferrer">
              Arcane Rushed
            </a>{' '}
            — community-transcribed card effect text and player-voted tiers. Tier opinions on this site are labelled as community.
          </li>
          <li>Steam community guides and discussions, store listings and press coverage, cited at the end of each guide.</li>
        </ul>
        <h2>Keeping it current</h2>
        <p>
          The game refreshes cards, dealers and heroes every season. To rebuild the data, re-download the sources and run <code>npm run data</code>, then{' '}
          <code>npm run images</code> for new card art. Strategy guides are hand-written and say which season they were checked against.
        </p>
      </div>
    </>
  )
}
