import { useEffect, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import { loadAll, type Indexes } from './data'

export function useAsync<T>(fn: () => Promise<T>, deps: unknown[] = []): T | null {
  const [value, setValue] = useState<T | null>(null)
  useEffect(() => {
    let alive = true
    fn().then(v => alive && setValue(v))
    return () => {
      alive = false
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps)
  return value
}

export function useIndexes(): Indexes | null {
  return useAsync(loadAll)
}

/** Keep a piece of filter state in the URL query string so filtered views are shareable. */
export function useQueryState(key: string, initial = ''): [string, (v: string) => void] {
  const [params, setParams] = useSearchParams()
  const value = params.get(key) ?? initial
  const set = (v: string) => {
    const next = new URLSearchParams(params)
    if (v === '' || v === initial) next.delete(key)
    else next.set(key, v)
    setParams(next, { replace: true })
  }
  return [value, set]
}

export function useDocumentTitle(title: string | null | undefined) {
  useEffect(() => {
    document.title = title ? `${title} · Arcane Rush Field Guide` : 'Arcane Rush Field Guide'
  }, [title])
}
