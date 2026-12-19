import { Link, useParams } from 'react-router-dom'
import { Markdown } from '../components/Markdown'
import { headingsOf, listDocs, loadDoc } from '../lib/content'
import { useAsync, useDocumentTitle } from '../lib/hooks'

export function Toc({ headings }: { headings: { depth: number; text: string; id: string }[] }) {
  if (headings.length < 3) return <div />
  return (
    <nav className="toc" aria-label="On this page">
      <strong>On this page</strong>
      <ul>
        {headings.map((h, i) => (
          <li key={`${h.id}-${i}`} className={`d${h.depth}`}>
            <a href={`#${h.id}`}>{h.text}</a>
          </li>
        ))}
      </ul>
    </nav>
  )
}

export function GuideIndex() {
  useDocumentTitle('Strategy guides')
  const docs = useAsync(() => listDocs('guides'))
  return (
    <>
      <div className="page-head">
        <h1>Strategy guides</h1>
        <p>Read these in order if you are new. Each one builds on the last; faction-specific strategy lives on each dealer’s page.</p>
      </div>
      {!docs ? (
        <p className="loading">Loading…</p>
      ) : docs.length === 0 ? (
        <div className="empty">Guides are being written.</div>
      ) : (
        <ol className="path">
          {docs.map(d => (
            <li key={d.path}>
              <Link to={`/guides/${d.slug}`}>
                <strong>{d.title}</strong>
                <span>{d.summary}</span>
              </Link>
            </li>
          ))}
        </ol>
      )}
    </>
  )
}

export function GuidePage() {
  const { slug = '' } = useParams()
  const doc = useAsync(() => loadDoc(`guides/${slug}`), [slug])
  const all = useAsync(() => listDocs('guides'))
  useDocumentTitle(doc?.title)
  if (doc === null && all) {
    return (
      <div className="empty">
        No guide called “{slug}”. <Link to="/guides">See all guides</Link>.
      </div>
    )
  }
  if (!doc) return <p className="loading">Loading…</p>
  const i = all?.findIndex(d => d.slug === slug) ?? -1
  const prev = i > 0 ? all![i - 1] : null
  const next = all && i >= 0 && i < all.length - 1 ? all[i + 1] : null
  return (
    <>
      <div className="crumbs">
        <Link to="/guides">Strategy guides</Link>
      </div>
      <div className="page-head">
        <h1>{doc.title}</h1>
        {doc.summary && <p>{doc.summary}</p>}
      </div>
      <div className="sheet-layout">
        <article>
          <Markdown source={doc.body} />
          <nav className="stats-line" style={{ justifyContent: 'space-between', marginTop: '1.5rem' }} aria-label="Guide navigation">
            {prev ? <Link to={`/guides/${prev.slug}`}>Previous: {prev.title}</Link> : <span />}
            {next ? <Link to={`/guides/${next.slug}`}>Next: {next.title}</Link> : <span />}
          </nav>
        </article>
        <Toc headings={headingsOf(doc.body)} />
      </div>
    </>
  )
}
