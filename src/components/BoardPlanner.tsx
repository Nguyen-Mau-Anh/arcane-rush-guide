import { useMemo, useRef, useState } from 'react'
import { refHref } from '../lib/content'
import type { GamePlan } from '../lib/combos'
import { rarityLabel, type Indexes, type Unit } from '../lib/data'
import { bestFirst, boardSeats, type BoardSeat, type Substitute } from '../lib/substitutes'
import { Img, NO_ART } from './Details'

function UnitRef({ u }: { u: Unit }) {
  return (
    <a className="ref ref-unit" data-ref-type="unit" data-ref-name={u.name} data-ref-id={u.id} href={refHref('unit', u.name, u.id)}>
      {u.name}
    </a>
  )
}

function SubList({ subs, dealer }: { subs: Substitute[]; dealer: string }) {
  if (!subs.length) return <>—</>
  return (
    <ul>
      {subs.map(s => (
        <li key={s.unit.id}>
          <UnitRef u={s.unit} />
          <small>
            {s.kind === 'same-slot' ? rarityLabel(s.unit.rarity) : `Tier ${s.unit.tier}${s.unit.dealer === dealer ? '' : ', neutral'}`} · {s.job ?? 'different job'}
          </small>
        </li>
      ))}
    </ul>
  )
}

function optionNote(s: Substitute, dealer: string) {
  const from = s.kind === 'same-slot' ? `Same slot, ${rarityLabel(s.unit.rarity)}` : `Tier ${s.unit.tier}${s.unit.dealer === dealer ? '' : ', neutral'}`
  return `${from} · ${s.job ?? 'different job'}`
}

/** One board slot: swipe sideways (or use the arrows) through the planned card and its alternatives. */
function SeatSwiper({ seat, slot, dealer, index, clash, onIndex }: { seat: BoardSeat & { card: Unit }; slot: number; dealer: string; index: number; clash?: number; onIndex: (i: number) => void }) {
  const track = useRef<HTMLDivElement>(null)
  const options = [{ unit: seat.card, note: 'Main pick' }, ...bestFirst(seat.subs).map(s => ({ unit: s.unit, note: optionNote(s, dealer) }))]
  const go = (i: number) => {
    const el = track.current
    if (!el) return
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    el.scrollTo({ left: i * el.clientWidth, behavior: reduced ? 'auto' : 'smooth' })
  }
  return (
    <li className={`seat${index > 0 ? ' seat-swapped' : ''}`}>
      <div
        ref={track}
        className="seat-track"
        onScroll={e => {
          const el = e.currentTarget
          if (!el.clientWidth) return
          const i = Math.round(el.scrollLeft / el.clientWidth)
          if (i !== index) onIndex(i)
        }}
      >
        {options.map((o, i) => (
          <div key={o.unit.id} className="seat-option" inert={i !== index}>
            <Img src={o.unit.image} fallback={NO_ART} />
            <UnitRef u={o.unit} />
            <small>{o.note}</small>
          </div>
        ))}
      </div>
      {clash !== undefined && <small className="seat-clash">Already in slot {clash}</small>}
      {options.length > 1 && (
        <div className="seat-nav" role="group" aria-label={`Slot ${slot} alternatives`}>
          <button type="button" aria-label="Previous card" disabled={index === 0} onClick={() => go(index - 1)}>
            ‹
          </button>
          <span aria-live="polite">
            <span className="visually-hidden">{options[index]?.unit.name}, </span>
            {index + 1}/{options.length}
          </span>
          <button type="button" aria-label="Next card" disabled={index === options.length - 1} onClick={() => go(index + 1)}>
            ›
          </button>
        </div>
      )}
    </li>
  )
}

/** The plan's final six; each slot can be swiped to its alternatives. */
export function BoardPlanner({ plan, dealer, idx }: { plan: GamePlan; dealer: string; idx: Indexes }) {
  const seats = useMemo(() => boardSeats(plan, dealer, idx.units), [plan, dealer, idx])
  const [picked, setPicked] = useState<Record<string, number>>({}) // planned card id -> option shown
  if (!seats.length) return null
  const indexOf = (s: BoardSeat) => (s.card ? (picked[s.card.id] ?? 0) : 0)
  const families = seats.map(s => (indexOf(s) ? bestFirst(s.subs)[indexOf(s) - 1]?.unit : s.card)?.family)
  return (
    <section className="board-plan">
      <h5>Final board</h5>
      <p className="board-hint">Missing a card? Swipe its slot left or right, or use the arrows, to see alternatives, best first.</p>
      {[0, 3].map(start => (
        <div key={start}>
          <div className="board-row-label">{start === 0 ? 'Front row' : 'Back row'}</div>
          <ol className="board-row" start={start + 1}>
            {seats.slice(start, start + 3).map((seat, i) => {
              const at = start + i
              const { card } = seat
              if (!card)
                return (
                  <li key={at} className="seat seat-open">
                    {seat.open}
                  </li>
                )
              // one unit slot can't fill two seats: flag an alternative that is already shown elsewhere
              const other = indexOf(seat) > 0 ? families.findIndex((f, k) => k !== at && f !== undefined && f === families[at]) : -1
              return (
                <SeatSwiper
                  key={card.id}
                  seat={{ ...seat, card }}
                  slot={at + 1}
                  dealer={dealer}
                  index={indexOf(seat)}
                  clash={other >= 0 ? other + 1 : undefined}
                  onIndex={n => setPicked(p => ({ ...p, [card.id]: n }))}
                />
              )
            })}
          </ol>
        </div>
      ))}
      <details className="loadout alternatives">
        <summary>All alternatives for each card</summary>
        <table>
          <thead>
            <tr>
              <th scope="col">Card</th>
              <th scope="col">Don’t own it: equip instead</th>
              <th scope="col">Not in the shop yet: play instead</th>
            </tr>
          </thead>
          <tbody>
            {seats.map(
              s =>
                s.card && (
                  <tr key={s.card.id}>
                    <td>
                      <UnitRef u={s.card} />
                    </td>
                    <td>
                      <SubList subs={s.subs.filter(x => x.kind === 'same-slot')} dealer={dealer} />
                    </td>
                    <td>
                      <SubList subs={s.subs.filter(x => x.kind === 'same-job')} dealer={dealer} />
                    </td>
                  </tr>
                ),
            )}
          </tbody>
        </table>
        <p className="board-hint">Matched automatically from the card text. Read the card before you commit to a swap.</p>
      </details>
    </section>
  )
}
