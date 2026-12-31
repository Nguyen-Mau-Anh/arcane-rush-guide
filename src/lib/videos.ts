import type { Video } from './data'

/** The 11-character YouTube id; the wiki sometimes keeps URL leftovers such as "&t=3s" on it. */
export function videoId(v: Video): string {
  return (v.yt_id ?? v.ytId ?? '').slice(0, 11)
}

/** Still listed by the wiki, but deleted or made private on YouTube (checked 2026-12-31). */
export const REMOVED_VIDEOS = new Set([
  'T04VjtDPiCc',
  'n1iKISlDrYM',
  'oV03lIS_zTw',
  'w7R0f_FDHvs',
  'emi4JMCbLno',
  'wHXbxvCtLhM',
  'L99joKlJIn8',
  'hpa5YEPbkas',
  '007aEWEjB1o',
  'Y7rwyzBN9k4',
  'N4a_ZqNMvUQ',
  'tTOaTopm-GI',
  'T52dMQQTW88',
  'cDb7z-fkqj4',
  'JzyS9aGIKxI',
  'fEPVg9ctknE',
  '1ZDImAzvUsg',
  'jII0HgtR7sg',
  'QUv9XmRLRrU',
  '3y9r5MgZDLU',
  'pkO9saPkl0E',
  '0nF9Mz10ic4',
])
