import { useEffect, useMemo, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Drawer, Img, NO_ART, SpellDetail } from '../components/Details'
import { norm, rarityKey, rarityLabel, RARITY_ORDER, type Item } from '../lib/data'
import { useDocumentTitle, useIndexes, useQueryState } from '../lib/hooks'
import { useCardParam } from './Units'

export default function Spells() {
  useDocumentTitle('Spells')
  const idx = useIndexes()
  const [q, setQ] = useQueryState('q')
  const [rarity, setRarity] = useQueryState('rarity')
  const [spellId, setSpell] = useCardParam('spell')
  const [params] = useSearchParams()
  const ref = params.get('ref')
  const refId = params.get('id')
  useEffect(() => {
    if (ref && idx) {
      const s = (refId ? idx.spellById.get(refId) : undefined) ?? idx.spellByName.get(ref)
      if (s) setSpell(s.id)
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ref, refId, idx])
  const list = useMemo(() => {
    if (!idx) return []
    const nq = norm(q)
    return idx.spells
      .filter(s => (!rarity || rarityKey(s.rarity) === rarity) && (!nq || norm(`${s.name} ${s.text ?? ''}`).includes(nq)))
      .sort((a, b) => (RARITY_ORDER[rarityKey(b.rarity)] ?? -1) - (RARITY_ORDER[rarityKey(a.rarity)] ?? -1) || a.name.localeCompare(b.name))
  }, [idx, q, rarity])
  const open = spellId && idx ? idx.spells.find(s => s.id === spellId) : null
  return (
    <>
      <div className="page-head">
        <h1>Spells</h1>
        <p>Dealer spells show up in the shop on a seasonal rotation. See Seasons for what is live when.</p>
      </div>
      <div className="filters">
        <label className="field">
          Search
          <input type="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Name or effect…" />
        </label>
        <label className="field">
          Rarity
          <select value={rarity} onChange={e => setRarity(e.target.value)}>
            <option value="">All rarities</option>
            {['common', 'rare', 'epic', 'legendary'].map(r => (
              <option key={r} value={r}>
                {rarityLabel(r)}
              </option>
            ))}
          </select>
        </label>
      </div>
      {!idx ? (
        <p className="loading">Loading spells…</p>
      ) : (
        <>
          <p className="result-count">
            {list.length} of {idx.spells.length} spells
          </p>
          <div className="grid">
            {list.map(s => (
              <button key={s.id} type="button" className={`tile rarity-${rarityKey(s.rarity)}`} onClick={() => setSpell(s.id)}>
                <Img src={s.image} alt="" fallback={NO_ART} />
                <span className="tile-name">{s.name}</span>
                <span className="tile-meta">{rarityLabel(s.rarity)}</span>
              </button>
            ))}
          </div>
        </>
      )}
      {open && idx && (
        <Drawer onClose={() => setSpell(null)} label={open.name}>
          <SpellDetail s={open} idx={idx} />
        </Drawer>
      )}
    </>
  )
}

export function Items() {
  useDocumentTitle('Treasures & tokens')
  const idx = useIndexes()
  const [q, setQ] = useQueryState('q')
  const [kind, setKind] = useQueryState('kind')
  const [open, setOpen] = useState<Item | null>(null)
  const kinds = useMemo(() => [...new Set(idx?.items.map(i => i.kind) ?? [])].sort(), [idx])
  const list = useMemo(() => {
    if (!idx) return []
    const nq = norm(q)
    return idx.items.filter(i => (!kind || i.kind === kind) && (!nq || norm(`${i.name} ${i.text ?? ''}`).includes(nq)))
  }, [idx, q, kind])
  return (
    <>
      <div className="page-head">
        <h1>Treasures & tokens</h1>
        <p>Everything else that can land on your board or in your hand: treasures, traps, modules, consumables and summoned tokens.</p>
      </div>
      <div className="filters">
        <label className="field">
          Search
          <input type="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Name…" />
        </label>
        <label className="field">
          Kind
          <select value={kind} onChange={e => setKind(e.target.value)}>
            <option value="">All kinds</option>
            {kinds.map(k => (
              <option key={k}>{k}</option>
            ))}
          </select>
        </label>
      </div>
      {!idx ? (
        <p className="loading">Loading…</p>
      ) : (
        <>
          <p className="result-count">
            {list.length} of {idx.items.length}
          </p>
          <div className="grid">
            {[...list].sort((a, b) => Number(!a.image) - Number(!b.image)).map(i => (
              <button key={i.id} type="button" className="tile" onClick={() => setOpen(i)}>
                <Img src={i.image} alt="" fallback={NO_ART} />
                <span className="tile-name">{i.name}</span>
                <span className="tile-meta">{i.kind}</span>
              </button>
            ))}
          </div>
        </>
      )}
      {open && (
        <Drawer onClose={() => setOpen(null)} label={open.name}>
          <div className="muted">{open.kind}</div>
          <h2>{open.name}</h2>
          <Img src={open.image} alt={open.name} style={{ maxWidth: '16rem', margin: '1rem 0' }} fallback={NO_ART} />
          {open.text && <div className="effect">{open.text}</div>}
          {open.goldenText && open.goldenText !== open.text && (
            <div className="effect golden">
              <small>Golden</small>
              {open.goldenText}
            </div>
          )}
          {!open.text && <p className="muted">No effect text in any data source for this card.</p>}
          {open.textSource && <p className="muted">Text source: {open.textSource}</p>}
          <p className="muted">ID {open.id}</p>
        </Drawer>
      )}
    </>
  )
}
