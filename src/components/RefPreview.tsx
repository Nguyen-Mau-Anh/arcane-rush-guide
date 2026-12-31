import { useEffect, useRef, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { dealerName, rarityKey, rarityLabel, relicText, resolveRef as resolve, type Dealer, type Hero, type Indexes, type Keyword, type Relic, type Item, type Spell, type Unit } from '../lib/data'
import { useIndexes } from '../lib/hooks'
import { Img, NO_ART } from './Details'
import { slugify } from '../lib/content'

interface Target {
  type: string
  name: string
  id: string
  rect: DOMRect
  href: string
  touch: boolean
}

export function resolveRef(idx: Indexes, type: string, name: string, id?: string | null): boolean {
  return resolve(idx, type, name, id) !== undefined
}

function PreviewBody({ idx, type, name, id }: { idx: Indexes; type: string; name: string; id?: string }) {
  if (type === 'unit') {
    const u = resolve(idx, 'unit', name, id) as Unit | undefined
    if (!u) return <p>No unit called “{name}” in the data.</p>
    return (
      <div className="preview-media">
        <Img src={u.image} fallback={NO_ART} />
        <div>
          <h4>{u.name}</h4>
          <div className="meta">
            <span className={`rarity-dot rarity-${rarityKey(u.rarity)}`} />
            {rarityLabel(u.rarity)} · Tier {u.tier} · {u.race}
          </div>
          <div className="meta">
            <span className="stat stat-atk">{u.attack ?? '?'}</span> / <span className="stat stat-hp">{u.health ?? '?'}</span>
            {u.goldenAttack != null && (
              <>
                {' '}· golden {u.goldenAttack}/{u.goldenHealth}
              </>
            )}
          </div>
          {u.effect && <p>{u.effect}</p>}
          {u.effectSource === 'card-art transcription' && <div className="meta">Text: card-art transcription</div>}
        </div>
      </div>
    )
  }
  if (type === 'hero') {
    const h = resolve(idx, 'hero', name, id) as Hero | undefined
    if (!h) return <p>No hero called “{name}” in the data.</p>
    return (
      <div className="preview-media">
        <Img src={h.image} fallback={NO_ART} />
        <div>
          <h4>{h.name}</h4>
          <div className="meta">
            {rarityLabel(h.rarity)} · {dealerName(idx, h.dealer)} · {h.abilityType}
            {h.goldCost ? ` · ${h.goldCost} coins` : ''}
          </div>
          <p>
            <strong>{h.abilityName}:</strong> {h.abilityText}
          </p>
        </div>
      </div>
    )
  }
  if (type === 'relic') {
    const r = resolve(idx, 'relic', name, id) as Relic | undefined
    if (!r) return <p>No relic called “{name}” in the data.</p>
    const top = r.levels[r.levels.length - 1]
    return (
      <div className="preview-media">
        <Img src={r.image} style={{ width: '4.5rem' }} />
        <div>
          <h4>{r.name}</h4>
          <div className="meta">
            {dealerName(idx, r.dealer)}
            {r.shopTier ? ` · shop tier ${r.shopTier}` : ''}
          </div>
          <p>{relicText(r)}</p>
          {top?.text && top.text !== relicText(r) && <p className="meta">Max level: {top.text}</p>}
        </div>
      </div>
    )
  }
  if (type === 'spell') {
    const s = resolve(idx, 'spell', name, id) as Spell | undefined
    if (!s) return <p>No spell called “{name}” in the data.</p>
    return (
      <div className="preview-media">
        <Img src={s.image} fallback={NO_ART} />
        <div>
          <h4>{s.name}</h4>
          <div className="meta">{rarityLabel(s.rarity)} spell</div>
          {s.text && <p>{s.text}</p>}
          {s.textSource && <div className="meta">Text: {s.textSource}</div>}
        </div>
      </div>
    )
  }
  if (type === 'kw') {
    const k = resolve(idx, 'kw', name) as Keyword | undefined
    if (!k) return <p>No keyword called “{name}”.</p>
    return (
      <div>
        <h4>{k.name}</h4>
        <p>{k.text}</p>
      </div>
    )
  }
  if (type === 'dealer') {
    const d = resolve(idx, 'dealer', name) as Dealer | undefined
    if (!d) return <p>Unknown dealer.</p>
    return (
      <div className="preview-media">
        <Img src={d.image} />
        <div>
          <h4>{d.name}</h4>
          <div className="meta">{d.faction}</div>
          {d.communitySummary?.identity && <p>{d.communitySummary.identity}</p>}
        </div>
      </div>
    )
  }
  if (type === 'item') {
    const it = resolve(idx, 'item', name, id) as Item | undefined
    if (!it) return <p>No card called “{name}” in the data.</p>
    return (
      <div className="preview-media">
        <Img src={it.image} fallback={NO_ART} />
        <div>
          <h4>{it.name}</h4>
          <div className="meta">{it.kind.replace(/-/g, ' ')}</div>
          {it.text && <p>{it.text}</p>}
          {it.textSource && <div className="meta">Text: {it.textSource}</div>}
        </div>
      </div>
    )
  }
  return <p>{name}</p>
}

/** Hover (mouse) or first tap (touch) on any `.ref` link shows the card it names. */
export function RefPreview() {
  const idx = useIndexes()
  const [target, setTarget] = useState<Target | null>(null)
  const lastPointer = useRef<string>('mouse')
  const nav = useNavigate()
  const boxRef = useRef<HTMLDivElement>(null)
  const [pos, setPos] = useState<{ left: number; top: number }>({ left: -9999, top: -9999 })

  useEffect(() => {
    const findRef = (e: Event) => (e.target as HTMLElement | null)?.closest?.('a.ref') as HTMLAnchorElement | null
    const describe = (a: HTMLAnchorElement, touch: boolean): Target => ({
      type: a.dataset.refType || 'unit',
      name: a.dataset.refName || a.textContent || '',
      id: a.dataset.refId || '',
      rect: a.getBoundingClientRect(),
      href: a.getAttribute('href') || '/',
      touch,
    })
    const onDown = (e: PointerEvent) => {
      lastPointer.current = e.pointerType
    }
    const onOver = (e: MouseEvent) => {
      if (lastPointer.current === 'touch') return
      const a = findRef(e)
      if (a) setTarget(describe(a, false))
    }
    const onOut = (e: MouseEvent) => {
      const a = findRef(e)
      if (a && !a.contains(e.relatedTarget as Node)) setTarget(t => (t && !t.touch ? null : t))
    }
    const onFocus = (e: FocusEvent) => {
      const a = findRef(e)
      if (a) setTarget(describe(a, false))
    }
    const onBlur = () => setTarget(t => (t && !t.touch ? null : t))
    const onClick = (e: MouseEvent) => {
      const a = findRef(e)
      if (!a) {
        if (!(e.target as HTMLElement).closest('.preview')) setTarget(t => (t?.touch ? null : t))
        return
      }
      if (lastPointer.current === 'touch') {
        e.preventDefault()
        setTarget(describe(a, true))
      }
    }
    const onScroll = () => setTarget(t => (t && !t.touch ? null : t))
    document.addEventListener('pointerdown', onDown, true)
    document.addEventListener('mouseover', onOver)
    document.addEventListener('mouseout', onOut)
    document.addEventListener('focusin', onFocus)
    document.addEventListener('focusout', onBlur)
    document.addEventListener('click', onClick, true)
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => {
      document.removeEventListener('pointerdown', onDown, true)
      document.removeEventListener('mouseover', onOver)
      document.removeEventListener('mouseout', onOut)
      document.removeEventListener('focusin', onFocus)
      document.removeEventListener('focusout', onBlur)
      document.removeEventListener('click', onClick, true)
      window.removeEventListener('scroll', onScroll)
    }
  }, [])

  useEffect(() => {
    if (!target || !boxRef.current) return
    const box = boxRef.current.getBoundingClientRect()
    const margin = 12
    let left = target.rect.left
    left = Math.max(margin, Math.min(left, window.innerWidth - box.width - margin))
    let top = target.rect.bottom + 8
    if (top + box.height > window.innerHeight - margin) top = Math.max(margin, target.rect.top - box.height - 8)
    setPos({ left, top })
  }, [target, idx])

  if (!target || !idx) return null
  return (
    <div
      ref={boxRef}
      className={`preview${target.touch ? ' touch' : ''}`}
      style={{ left: pos.left, top: pos.top }}
      role="tooltip"
    >
      <PreviewBody idx={idx} type={target.type} name={target.name} id={target.id} />
      {target.touch && (
        <a
          className="open"
          href={target.href}
          onClick={e => {
            e.preventDefault()
            setTarget(null)
            nav(target.href)
          }}
        >
          Open {target.type === 'kw' ? 'keyword' : target.type} page
        </a>
      )}
    </div>
  )
}

export { slugify }
