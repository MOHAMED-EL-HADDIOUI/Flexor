"use client"

import { Navbar } from "./navbar"
import { Sidebar } from "./sidebar"
import { CommandPalette, useCommandPalette } from "./command-palette"
import { PageTransition } from "./page-transition"

interface AppLayoutProps {
  children: React.ReactNode
}

export function AppLayout({ children }: AppLayoutProps) {
  const { open, setOpen } = useCommandPalette()

  return (
    <div className="min-h-screen bg-background">
      <CommandPalette open={open} onClose={() => setOpen(false)} />
      <Navbar onCommandPaletteOpen={() => setOpen(true)} />
      <div className="flex">
        <Sidebar />
        <main className="flex-1 min-h-[calc(100vh-64px)]">
          <PageTransition>
            {children}
          </PageTransition>
        </main>
      </div>
    </div>
  )
}
