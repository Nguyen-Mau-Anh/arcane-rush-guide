import { createContext, useContext } from 'react'

export interface Menu {
  open: boolean
  toggle: () => void
}
/** Lets a page put its own menu button where the top bar isn't visible. */
export const MenuContext = createContext<Menu>({ open: false, toggle: () => {} })

export function MenuButton({ className = '' }: { className?: string }) {
  const { open, toggle } = useContext(MenuContext)
  return (
    <button type="button" className={`menu-btn ${className}`} aria-label="Menu" aria-expanded={open} aria-controls="rail" onClick={toggle}>
      <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" strokeWidth="2.25" strokeLinecap="round" aria-hidden="true">
        <path d="M4 7h16M4 12h16M4 17h16" />
      </svg>
    </button>
  )
}
