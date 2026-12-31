// Cards the reader marked as "don't have", by unit id. Kept in this browser only.
import { useSyncExternalStore } from 'react'

const KEY = 'arcane-rush:missing-cards'
const listeners = new Set<() => void>()

function read(): ReadonlySet<string> {
  try {
    const ids: unknown = JSON.parse(localStorage.getItem(KEY) ?? '[]')
    return new Set(Array.isArray(ids) ? ids.filter((x): x is string => typeof x === 'string') : [])
  } catch {
    return new Set() // storage blocked or unreadable: start empty
  }
}

let current = read()

export function setMissing(id: string, isMissing: boolean) {
  const next = new Set(current)
  if (isMissing) next.add(id)
  else next.delete(id)
  current = next
  try {
    localStorage.setItem(KEY, JSON.stringify([...next]))
  } catch {
    // still works until the page is closed
  }
  listeners.forEach(f => f())
}

export function useMissing(): ReadonlySet<string> {
  return useSyncExternalStore(
    f => {
      listeners.add(f)
      return () => listeners.delete(f)
    },
    () => current,
  )
}
