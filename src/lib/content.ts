// Markdown content (src/content/**.md) with YAML-ish front matter and typed wiki-links: [[unit:Name]], [[hero:Name]] ...
import { Marked, type TokenizerAndRendererExtension } from 'marked'

export interface Doc {
  path: string // e.g. "guides/getting-started"
  slug: string // e.g. "getting-started"
  section: string // e.g. "guides"
  title: string
  summary: string
  order: number
  body: string
}

// research/ holds the writers' raw source notes — not published.
const raw = import.meta.glob(['../content/guides/*.md', '../content/dealers/*.md'], { query: '?raw', import: 'default' }) as Record<
  string,
  () => Promise<string>
>

function parseFrontMatter(src: string): { meta: Record<string, string>; body: string } {
  const m = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?/.exec(src)
  if (!m) return { meta: {}, body: src }
  const meta: Record<string, string> = {}
  for (const line of m[1].split(/\r?\n/)) {
    const kv = /^([A-Za-z_][\w-]*)\s*:\s*(.*)$/.exec(line)
    if (kv) meta[kv[1]] = kv[2].trim().replace(/^["'](.*)["']$/, '$1')
  }
  return { meta, body: src.slice(m[0].length) }
}

function toDoc(file: string, src: string): Doc {
  const path = file.replace('../content/', '').replace(/\.md$/, '')
  const [section, ...rest] = path.split('/')
  const slug = rest.join('/') || section
  const { meta, body } = parseFrontMatter(src)
  const h1 = /^#\s+(.+)$/m.exec(body)
  return {
    path,
    slug,
    section: rest.length ? section : '',
    title: meta.title || h1?.[1] || slug,
    summary: meta.summary || '',
    order: Number(meta.order ?? 999),
    body: body.replace(/^#\s+.+\r?\n/, ''), // the page renders its own title
  }
}

const docCache = new Map<string, Promise<Doc>>()
export function loadDoc(path: string): Promise<Doc | null> {
  const file = `../content/${path}.md`
  const loader = raw[file]
  if (!loader) return Promise.resolve(null)
  if (!docCache.has(path)) docCache.set(path, loader().then(src => toDoc(file, src)))
  return docCache.get(path)!
}

export function listPaths(section: string): string[] {
  return Object.keys(raw)
    .filter(f => f.startsWith(`../content/${section}/`))
    .map(f => f.replace('../content/', '').replace(/\.md$/, ''))
}

export async function listDocs(section: string): Promise<Doc[]> {
  const docs = await Promise.all(listPaths(section).map(p => loadDoc(p)))
  return (docs.filter(Boolean) as Doc[]).sort((a, b) => a.order - b.order || a.title.localeCompare(b.title))
}

// ---------- rendering ----------
const REF_TYPES = ['unit', 'hero', 'relic', 'spell', 'kw', 'dealer', 'item'] as const
export type RefType = (typeof REF_TYPES)[number]

export function refHref(type: string, name: string, id?: string | null): string {
  const q = encodeURIComponent(name)
  const i = id ? `&id=${encodeURIComponent(id)}` : ''
  switch (type) {
    case 'unit': return `/units?ref=${q}${i}`
    case 'hero': return `/heroes?ref=${q}${i}`
    case 'relic': return `/relics?ref=${q}${i}`
    case 'spell': return `/spells?ref=${q}${i}`
    case 'item': return `/items?q=${q}`
    case 'kw': return `/keywords#${slugify(name)}`
    case 'dealer': return `/dealers/${name}`
    default: return `/search?q=${q}`
  }
}

export function slugify(s: string): string {
  return s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')
}

const escapeHtml = (s: string) => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]!)

const wikiLink: TokenizerAndRendererExtension = {
  name: 'wikiLink',
  level: 'inline',
  start(src: string) {
    const i = src.indexOf('[[')
    return i < 0 ? undefined : i
  },
  tokenizer(src: string) {
    // [[type:Name]], [[type:Name|label]], and [[type:Name#Id]] / [[type:Name#Id|label]] when the name is shared
    const m = /^\[\[(?:(unit|hero|relic|spell|kw|dealer|item):)?([^\]|#]+?)(?:#([A-Za-z0-9_.-]+))?(?:\|([^\]]+))?\]\]/.exec(src)
    if (!m) return undefined
    return { type: 'wikiLink', raw: m[0], refType: m[1] || 'unit', name: m[2].trim(), id: m[3] || '', label: (m[4] || m[2]).trim() }
  },
  renderer(token) {
    const t = token as unknown as { refType: string; name: string; id: string; label: string }
    const label = t.refType === 'dealer' ? t.label.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase()) : t.label
    const idAttr = t.id ? ` data-ref-id="${escapeHtml(t.id)}"` : ''
    return `<a class="ref ref-${t.refType}" data-ref-type="${t.refType}" data-ref-name="${escapeHtml(t.name)}"${idAttr} href="${refHref(t.refType, t.name, t.id)}">${escapeHtml(label)}</a>`
  },
}

const marked = new Marked({ gfm: true, breaks: false })
marked.use({
  extensions: [wikiLink],
  renderer: {
    heading({ tokens, depth }) {
      const text = this.parser.parseInline(tokens)
      const plain = text
        .replace(/<[^>]+>/g, '')
        .replace(/&(amp|lt|gt|quot|#39);/g, (_, e: string) => ({ amp: '&', lt: '<', gt: '>', quot: '"', '#39': "'" })[e]!)
      const id = slugify(plain)
      return `<h${depth} id="${id}"><a class="anchor" href="#${id}" aria-hidden="true" tabindex="-1">§</a>${text}</h${depth}>\n`
    },
    link({ href, title, tokens }) {
      const text = this.parser.parseInline(tokens)
      const external = /^https?:\/\//.test(href)
      const t = title ? ` title="${escapeHtml(title)}"` : ''
      return external
        ? `<a href="${escapeHtml(href)}"${t} target="_blank" rel="noopener noreferrer">${text}</a>`
        : `<a href="${escapeHtml(href)}"${t}>${text}</a>`
    },
    table(token) {
      const html = marked.Renderer.prototype.table.call(this, token)
      return `<div class="table-wrap">${html}</div>`
    },
  },
})

export function renderMarkdown(md: string): string {
  return marked.parse(md, { async: false }) as string
}

export function headingsOf(md: string): { depth: number; text: string; id: string }[] {
  const out: { depth: number; text: string; id: string }[] = []
  let inFence = false
  for (const line of md.split(/\r?\n/)) {
    if (/^```/.test(line)) inFence = !inFence
    if (inFence) continue
    const m = /^(#{2,3})\s+(.+)$/.exec(line)
    if (!m) continue
    const text = m[2].replace(/\[\[(?:\w+:)?([^\]|#]+)(?:#[^\]|]+)?(?:\|([^\]]+))?\]\]/g, (_, a, b) => b || a).replace(/[*_`]/g, '')
    out.push({ depth: m[1].length, text, id: slugify(text) })
  }
  return out
}
