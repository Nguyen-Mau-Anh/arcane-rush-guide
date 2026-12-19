import { useEffect, useMemo, useRef } from 'react'
import { useNavigate } from 'react-router-dom'
import { renderMarkdown } from '../lib/content'
import { useIndexes } from '../lib/hooks'
import { resolveRef } from './RefPreview'

/** Renders guide markdown; internal links navigate client-side; unresolved [[refs]] are flagged. */
export function Markdown({ source, className = 'sheet' }: { source: string; className?: string }) {
  const html = useMemo(() => renderMarkdown(source), [source])
  const ref = useRef<HTMLDivElement>(null)
  const nav = useNavigate()
  const idx = useIndexes()

  useEffect(() => {
    const el = ref.current
    if (!el) return
    const onClick = (e: MouseEvent) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey) return
      const a = (e.target as HTMLElement).closest('a') as HTMLAnchorElement | null
      if (!a || a.target === '_blank') return
      const href = a.getAttribute('href') || ''
      if (href.startsWith('/')) {
        e.preventDefault()
        nav(href)
      }
    }
    el.addEventListener('click', onClick)
    return () => el.removeEventListener('click', onClick)
  }, [nav])

  useEffect(() => {
    const el = ref.current
    if (!el || !idx) return
    el.querySelectorAll<HTMLAnchorElement>('a.ref').forEach(a => {
      const ok = resolveRef(idx, a.dataset.refType || 'unit', a.dataset.refName || '', a.dataset.refId)
      a.classList.toggle('ref-missing', !ok)
    })
  }, [html, idx])

  return <div ref={ref} className={className} dangerouslySetInnerHTML={{ __html: html }} />
}
