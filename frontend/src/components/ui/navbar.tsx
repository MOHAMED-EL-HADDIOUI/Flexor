"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"
import { Brain, Search, Command } from "lucide-react"
import { cn } from "@/lib/utils"
import { NotificationBell } from "./notification-bell"
import { MobileNav } from "./mobile-nav"

const navItems = [
  { href: "/dashboard", label: "Dashboard" },
  { href: "/challenges", label: "Challenges" },
  { href: "/progress", label: "Progress" },
  { href: "/achievements", label: "Achievements" },
  { href: "/leaderboard", label: "Leaderboard" },
]

interface NavbarProps {
  onCommandPaletteOpen?: () => void
}

export function Navbar({ onCommandPaletteOpen }: NavbarProps) {
  const pathname = usePathname()

  return (
    <header className="border-b border-white/5 px-6 py-4 sticky top-0 z-40 bg-background/80 backdrop-blur-xl">
      <div className="max-w-7xl mx-auto flex items-center justify-between">
        {/* Logo */}
        <div className="flex items-center gap-6">
          <Link href="/dashboard" className="flex items-center gap-2 group">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-purple-500 to-blue-500 flex items-center justify-center shadow-lg shadow-purple-500/25 group-hover:shadow-purple-500/40 transition-shadow">
              <Brain className="w-4 h-4 text-white" />
            </div>
            <span className="font-bold">Flexor</span>
          </Link>

          {/* Nav links */}
          <nav className="hidden md:flex items-center gap-1">
            {navItems.map((item) => {
              const isActive = pathname === item.href
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={cn(
                    "px-4 py-2 rounded-lg text-sm font-medium transition-all duration-300",
                    isActive
                      ? "bg-white/10 text-white"
                      : "text-muted-foreground hover:text-foreground hover:bg-white/5"
                  )}
                >
                  {item.label}
                </Link>
              )
            })}
          </nav>
        </div>

        {/* Right side */}
        <div className="flex items-center gap-3">
          {/* Command palette trigger */}
          <button
            onClick={onCommandPaletteOpen}
            className="hidden md:flex items-center gap-2 px-3 py-1.5 text-sm text-muted-foreground bg-white/5 hover:bg-white/10 rounded-lg border border-white/10 transition-colors"
          >
            <Search className="w-4 h-4" />
            <span>Search</span>
            <kbd className="ml-2 flex items-center gap-0.5 px-1.5 py-0.5 text-[10px] bg-white/5 rounded border border-white/10">
              <Command className="w-3 h-3" />K
            </kbd>
          </button>

          <NotificationBell />
          <MobileNav />
        </div>
      </div>
    </header>
  )
}
