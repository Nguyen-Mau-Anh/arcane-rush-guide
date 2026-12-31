import { useMemo } from 'react'
import { refHref } from '../lib/content'
import type { GamePlan } from '../lib/combos'
import { rarityLabel, type Indexes, type Unit } from '../lib/data'
import { setMissing, useMissing } from '../lib/missing'
import { boardSeats, resolveBoard, type Substitute } from '../lib/substitutes'
import { Img, NO_ART } from './Details'

function UnitRef({ u }: { u: Unit }) {
  return (
    <a className="ref ref-unit" data-ref-type="unit" data-ref-name={u.name} data-ref-id={u.id} href={refHref('unit', u.name, u.id)}>
      {u.name}
    </a>
  )
}

function SubList({ subs, missing, dealer }: { subs: Substitute[]; missing: ReadonlySet<string>; dealer: string }) {
  if (!subs.length) return <>—</>
  return (
    <ul>
      {subs.map(s => (
        <li key={s.unit.id} className={missing.has(s.unit.id) ? 'is-missing' : undefined}>
          <UnitRef u={s.unit} />
          <small>
            {s.kind === 'same-slot' ? rarityLabel(s.unit.rarity) : `Tier ${s.unit.tier}${s.unit.dealer === dealer ? '' : ', neutral'}`} · {s.job ?? 'different job'}
          </small>
        </li>
      ))}
    </ul>
  )
}

/** The plan's final six, with stand-ins for any card the reader doesn't have. */
export function BoardPlanner({ plan, dealer, idx }: { plan: GamePlan; dealer: string; idx: Indexes }) {
  const missing = useMissing()
  const seats = useMemo(() => boardSeats(plan, dealer, idx.units), [plan, dealer, idx])
  const board = resolveBoard(seats, missing)
  if (!seats.length) return null
  return (
    <section className="board-plan">
      <h5>Final board</h5>
      <p className="board-hint">Missing a card? Press “Don’t have it” and the best stand-in takes its place.</p>
      {[0, 3].map(start => (
        <div key={start}>
          <div className="board-row-label">{start === 0 ? 'Front row' : 'Back row'}</div>
          <ol className="board-row" start={start + 1}>
            {seats.slice(start, start + 3).map((seat, i) => {
              const u = board[start + i]
              const card = seat.card
              if (!card)
                return (
                  <li key={i} className="seat seat-open">
                    {seat.open}
                  </li>
                )
              const swapped = u?.id !== card.id
              const job = seat.subs.find(s => s.unit.id === u?.id)?.job
              return (
                <li key={i} className={`seat${swapped ? ' seat-swapped' : ''}`}>
                  {u ? (
                    <>
                      <Img src={u.image} fallback={NO_ART} />
                      <UnitRef u={u} />
                    </>
                  ) : (
                    <span className="seat-none">No stand-in left. Use your strongest spare unit.</span>
                  )}
                  {swapped && (
                    <small>
                      for {card.name}
                      {u ? `: ${job ?? 'fits the slot, different job'}` : ''}
                    </small>
                  )}
                  {u && (
                    <button type="button" onClick={() => setMissing(u.id, true)} aria-label={`Don’t have ${u.name}`}>
                      Don’t have it
                    </button>
                  )}
                  {swapped && (
                    <button type="button" onClick={() => setMissing(card.id, false)} aria-label={`I have ${card.name}`}>
                      Undo
                    </button>
                  )}
                </li>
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
                      <SubList subs={s.subs.filter(x => x.kind === 'same-slot')} missing={missing} dealer={dealer} />
                    </td>
                    <td>
                      <SubList subs={s.subs.filter(x => x.kind === 'same-job')} missing={missing} dealer={dealer} />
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
