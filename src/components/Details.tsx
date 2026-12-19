import { useEffect, type ReactNode } from 'react'
import { Link } from 'react-router-dom'
import { dealerName, rarityKey, rarityLabel, type Hero, type Indexes, type Relic, type Spell, type Unit } from '../lib/data'

export function Drawer({ onClose, children, label }: { onClose: () => void; children: ReactNode; label: string }) {
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && onClose()
    document.addEventListener('keydown', onKey)
    const prev = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    return () => {
      document.removeEventListener('keydown', onKey)
      document.body.style.overflow = prev
    }
  }, [onClose])
  return (
    <>
      <div className="drawer-scrim" onClick={onClose} />
      <aside className="drawer" role="dialog" aria-modal="true" aria-label={label}>
        <button className="drawer-close" onClick={onClose} autoFocus>
          Close
        </button>
        {children}
      </aside>
    </>
  )
}

export function Img({ src, alt = '', className, style }: { src?: string | null; alt?: string; className?: string; style?: React.CSSProperties }) {
  if (!src) return null
  return (
    <img
      src={src}
      alt={alt}
      loading="lazy"
      decoding="async"
      className={className}
      style={style}
      onError={e => {
        ;(e.currentTarget as HTMLImageElement).style.visibility = 'hidden'
      }}
    />
  )
}

export function UnitDetail({ u, idx }: { u: Unit; idx: Indexes }) {
  const versions = u.family ? idx.units.filter(x => x.family === u.family).sort((a, b) => (a.version ?? 0) - (b.version ?? 0)) : []
  return (
    <div>
      <div className="muted">
        <span className={`rarity-dot rarity-${rarityKey(u.rarity)}`} />
        {rarityLabel(u.rarity)} · Tier {u.tier} · {u.race}
        {u.dealer && (
          <>
            {' '}· <Link to={`/dealers/${u.dealer}`}>{dealerName(idx, u.dealer)}</Link>
          </>
        )}
      </div>
      <h2>{u.name}</h2>
      <div className="card-pair">
        <figure>
          <Img src={u.image} alt={`${u.name} card`} />
          <figcaption>Normal</figcaption>
        </figure>
        <figure>
          <Img src={u.goldenImage} alt={`${u.name} golden card`} />
          <figcaption>Golden</figcaption>
        </figure>
      </div>
      <dl className="facts">
        <dt>Stats</dt>
        <dd>
          <span className="stat stat-atk">{u.attack ?? '?'}</span> DMG / <span className="stat stat-hp">{u.health ?? '?'}</span> HP
        </dd>
        <dt>Golden stats</dt>
        <dd>
          <span className="stat stat-atk">{u.goldenAttack ?? '?'}</span> DMG / <span className="stat stat-hp">{u.goldenHealth ?? '?'}</span> HP
        </dd>
        {u.keywords.length > 0 && (
          <>
            <dt>Keywords</dt>
            <dd>
              {u.keywords.map((k, i) => (
                <span key={k}>
                  {i > 0 && ', '}
                  <Link to={`/keywords#${k.toLowerCase().replace(/[^a-z0-9]+/g, '-')}`}>{k}</Link>
                </span>
              ))}
            </dd>
          </>
        )}
        {u.communityTier && (
          <>
            <dt>Community tier</dt>
            <dd>
              <span className={`tier-badge ctier-${u.communityTier}`}>{u.communityTier}</span>
            </dd>
          </>
        )}
        {u.inPool === false && (
          <>
            <dt>Availability</dt>
            <dd>Not in the current dealer pool data</dd>
          </>
        )}
        <dt>Card ID</dt>
        <dd className="muted">{u.id}</dd>
      </dl>
      {u.effect && (
        <div className="effect">
          <small>Effect</small>
          {u.effect}
        </div>
      )}
      {u.goldenEffect && u.goldenEffect !== u.effect && (
        <div className="effect golden">
          <small>Golden effect</small>
          {u.goldenEffect}
        </div>
      )}
      {!u.effect && <p className="muted">Effect text isn’t transcribed for this version yet — read it from the card art above.</p>}
      {u.effect && u.effectAsOf && (
        <p className="muted" style={{ fontSize: '0.85rem' }}>
          Text source: {u.effectSource === 'card-art transcription' ? 'card-art transcription (official wiki)' : u.effectAsOf.source}
          {u.effectAsOf.appVersion ? `, app ${u.effectAsOf.appVersion}` : ''}
          {u.effectAsOf.syncedAt ? `, synced ${u.effectAsOf.syncedAt}` : ''}
          {u.effectAsOf.patch ? `, patch ${u.effectAsOf.patch}` : ''}. Stats: official wiki{u.statsAsOf?.patch ? `, patch ${u.statsAsOf.patch}` : ''}.
        </p>
      )}
      {u.recheck && (
        <p role="note" style={{ borderLeft: '3px solid var(--felt-line)', paddingLeft: '0.6rem', fontSize: '0.9rem' }}>
          <strong>Check in game:</strong> {u.recheck.note}
        </p>
      )}
      {versions.length > 1 && (
        <>
          <h3>Other versions of this card</h3>
          <div className="grid" style={{ gridTemplateColumns: 'repeat(auto-fill, minmax(7rem, 1fr))' }}>
            {versions.map(v => (
              <Link key={v.id} to={`?card=${v.id}`} className={`tile rarity-${rarityKey(v.rarity)}`} replace>
                <Img src={v.image} alt="" />
                <span className="tile-name">{v.name}</span>
                <span className="tile-meta">{rarityLabel(v.rarity)}</span>
              </Link>
            ))}
          </div>
        </>
      )}
    </div>
  )
}

export function HeroDetail({ h, idx }: { h: Hero; idx: Indexes }) {
  return (
    <div>
      <div className="muted">
        <span className={`rarity-dot rarity-${rarityKey(h.rarity)}`} />
        {rarityLabel(h.rarity)} hero
        {h.dealer && (
          <>
            {' '}· <Link to={`/dealers/${h.dealer}`}>{dealerName(idx, h.dealer)}</Link>
          </>
        )}
      </div>
      <h2>{h.name}</h2>
      <Img src={h.image} alt={h.name} style={{ maxWidth: '16rem', margin: '1rem 0', borderRadius: 10 }} />
      <div className="effect">
        <small>
          {h.abilityType}
          {h.goldCost ? ` · costs ${h.goldCost}` : ''}
        </small>
        <strong>{h.abilityName}.</strong> {h.abilityText}
      </div>
      {h.community && (h.community.tier || h.community.pickNote || (h.community.why?.length ?? 0) > 0) && (
        <dl className="facts">
          {h.community.tier && (
            <>
              <dt>Community tier</dt>
              <dd>
                <span className={`tier-badge ctier-${h.community.tier}`}>{h.community.tier}</span>
                {h.community.recommended ? ' · recommended' : ''}
              </dd>
            </>
          )}
          {(h.community.why?.length ?? 0) > 0 && (
            <>
              <dt>Strengths</dt>
              <dd>{h.community.why!.join(', ')}</dd>
            </>
          )}
          {h.community.pickNote && (
            <>
              <dt>When to pick</dt>
              <dd>{h.community.pickNote}</dd>
            </>
          )}
        </dl>
      )}
      <p className="muted">Hero ID {h.id}</p>
    </div>
  )
}

export function RelicDetail({ r, idx }: { r: Relic; idx: Indexes }) {
  return (
    <div>
      <div className="muted">
        Relic
        {r.dealer && (
          <>
            {' '}· <Link to={`/dealers/${r.dealer}`}>{dealerName(idx, r.dealer)}</Link>
          </>
        )}
        {r.shopTier ? ` · shop tier ${r.shopTier}` : ''}
      </div>
      <h2>{r.name}</h2>
      <Img src={r.image} alt={r.name} style={{ width: '8rem', margin: '1rem 0' }} />
      {r.levels.filter(l => l.text).map(l => (
        <div key={l.id} className="effect">
          <small>
            Level {l.level} · {rarityLabel(l.rarity)}
          </small>
          {l.text}
        </div>
      ))}
    </div>
  )
}

export function SpellDetail({ s, idx }: { s: Spell; idx: Indexes }) {
  return (
    <div>
      <div className="muted">
        {rarityLabel(s.rarity)} spell
        {s.dealer && (
          <>
            {' '}· <Link to={`/dealers/${s.dealer}`}>{dealerName(idx, s.dealer)}</Link>
          </>
        )}
      </div>
      <h2>{s.name}</h2>
      <Img src={s.image} alt={s.name} style={{ maxWidth: '14rem', margin: '1rem 0' }} />
      {s.text ? <div className="effect">{s.text}</div> : <p className="muted">No effect text in any data source for this spell{s.image ? ' — read it from the card art' : ''}.</p>}
      {s.goldenText && s.goldenText !== s.text && (
        <div className="effect golden">
          <small>Golden</small>
          {s.goldenText}
        </div>
      )}
      {s.textSource && <p className="muted" style={{ fontSize: '0.85rem' }}>Text source: {s.textSource}</p>}
    </div>
  )
}
