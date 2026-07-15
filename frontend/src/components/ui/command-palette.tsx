"use client"

import { useEffect, useState, useCallback } from "react"
import { useRouter } from "next/navigation"
import { Search, Home, Target, BarChart3, Award, Trophy, HelpCircle, Settings, Users, FileText, LogOut, Zap, ArrowRight, Hash } from "lucide-react"
import { cn } from "@/lib/utils"

interface CommandItem {
  id: string
  label: string
  description?: string
  icon: typeof Search
  shortcut?: string
  action: () => void
  category: string
}

interface CommandPaletteProps {
  open: boolean
  onClose: () => void
}

export function CommandPalette({ open, onClose }: CommandPaletteProps) {
  const router = useRouter()
  const [query, setQuery] = useState("")
  const [selectedIndex, setSelectedIndex] = useState(0)

  const commands: CommandItem[] = [
    {
      id: "dashboard",
      label: "Dashboard",
      description: "Go to dashboard",
      icon: Home,
      shortcut: "G D",
      action: () => { router.push("/dashboard"); onClose() },
      category: "Navigation",
    },
    {
      id: "challenges",
      label: "Challenges",
      description: "Browse all challenges",
      icon: Target,
      shortcut: "G C",
      action: () => { router.push("/challenges"); onClose() },
      category: "Navigation",
    },
    {
      id: "start-challenge",
      label: "Start Today's Challenge",
      description: "Begin a new mental rep",
      icon: Zap,
      shortcut: "S",
      action: () => { router.push("/challenges"); onClose() },
      category: "Actions",
    },
    {
      id: "progress",
      label: "Progress",
      description: "View your progress",
      icon: BarChart3,
      shortcut: "G P",
      action: () => { router.push("/progress"); onClose() },
      category: "Navigation",
    },
    {
      id: "achievements",
      label: "Achievements",
      description: "View your achievements",
      icon: Award,
      shortcut: "G A",
      action: () => { router.push("/achievements"); onClose() },
      category: "Navigation",
    },
    {
      id: "leaderboard",
      label: "Leaderboard",
      description: "View global rankings",
      icon: Trophy,
      shortcut: "G L",
      action: () => { router.push("/leaderboard"); onClose() },
      category: "Navigation",
    },
    {
      id: "coach",
      label: "AI Coach",
      description: "Get help from AI coach",
      icon: HelpCircle,
      shortcut: "G H",
      action: () => { router.push("/coach"); onClose() },
      category: "Navigation",
    },
    {
      id: "reports",
      label: "Reports",
      description: "View your reports",
      icon: FileText,
      shortcut: "G R",
      action: () => { router.push("/reports"); onClose() },
      category: "Navigation",
    },
    {
      id: "team",
      label: "Team",
      description: "View team dashboard",
      icon: Users,
      action: () => { router.push("/team"); onClose() },
      category: "Navigation",
    },
    {
      id: "settings",
      label: "Settings",
      description: "Open settings",
      icon: Settings,
      shortcut: "G ,",
      action: () => { router.push("/settings"); onClose() },
      category: "Navigation",
    },
    {
      id: "logout",
      label: "Sign Out",
      description: "Sign out of your account",
      icon: LogOut,
      action: () => {
        localStorage.removeItem("token")
        router.push("/login")
        onClose()
      },
      category: "Account",
    },
  ]

  const filtered = commands.filter(
    (cmd) =>
      cmd.label.toLowerCase().includes(query.toLowerCase()) ||
      cmd.description?.toLowerCase().includes(query.toLowerCase()) ||
      cmd.category.toLowerCase().includes(query.toLowerCase())
  )

  const grouped = filtered.reduce((acc, cmd) => {
    if (!acc[cmd.category]) acc[cmd.category] = []
    acc[cmd.category].push(cmd)
    return acc
  }, {} as Record<string, CommandItem[]>)

  const flatList = Object.values(grouped).flat()

  useEffect(() => {
    setSelectedIndex(0)
  }, [query])

  useEffect(() => {
    setSelectedIndex(0)
  }, [open])

  const handleKeyDown = useCallback(
    (e: KeyboardEvent) => {
      if (e.key === "ArrowDown") {
        e.preventDefault()
        setSelectedIndex((i) => Math.min(i + 1, flatList.length - 1))
      } else if (e.key === "ArrowUp") {
        e.preventDefault()
        setSelectedIndex((i) => Math.max(i - 1, 0))
      } else if (e.key === "Enter" && flatList[selectedIndex]) {
        e.preventDefault()
        flatList[selectedIndex].action()
      } else if (e.key === "Escape") {
        onClose()
      }
    },
    [flatList, selectedIndex, onClose]
  )

  useEffect(() => {
    if (open) {
      document.addEventListener("keydown", handleKeyDown)
      return () => document.removeEventListener("keydown", handleKeyDown)
    }
  }, [open, handleKeyDown])

  if (!open) return null

  let itemIndex = 0

  return (
    <div className="fixed inset-0 z-[1900] flex items-start justify-center pt-[20vh]">
      {/* Backdrop */}
      <div
        className="absolute inset-0 bg-black/60 backdrop-blur-sm"
        onClick={onClose}
      />

      {/* Palette */}
      <div className="relative w-full max-w-xl mx-4 animate-scale-in">
        <div className="glass-card overflow-hidden border border-white/10 shadow-2xl">
          {/* Search input */}
          <div className="flex items-center gap-3 px-4 py-3 border-b border-white/5">
            <Search className="w-5 h-5 text-muted-foreground" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Type a command or search..."
              className="flex-1 bg-transparent text-sm focus:outline-none placeholder:text-muted-foreground"
              autoFocus
            />
            <kbd className="hidden sm:inline-flex items-center gap-1 px-2 py-1 text-xs text-muted-foreground bg-white/5 rounded border border-white/10">
              ESC
            </kbd>
          </div>

          {/* Results */}
          <div className="max-h-80 overflow-y-auto p-2">
            {Object.entries(grouped).map(([category, items]) => (
              <div key={category} className="mb-2">
                <div className="px-3 py-1.5 text-xs font-medium text-muted-foreground">
                  {category}
                </div>
                {items.map((cmd) => {
                  const currentIndex = itemIndex++
                  const isSelected = currentIndex === selectedIndex
                  return (
                    <button
                      key={cmd.id}
                      onClick={cmd.action}
                      onMouseEnter={() => setSelectedIndex(currentIndex)}
                      className={cn(
                        "w-full flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm transition-colors",
                        isSelected
                          ? "bg-white/10 text-white"
                          : "text-muted-foreground hover:bg-white/5 hover:text-foreground"
                      )}
                    >
                      <cmd.icon className={cn("w-4 h-4", isSelected && "text-purple-400")} />
                      <div className="flex-1 text-left">
                        <div className="font-medium">{cmd.label}</div>
                        {cmd.description && (
                          <div className="text-xs text-muted-foreground">{cmd.description}</div>
                        )}
                      </div>
                      {cmd.shortcut && (
                        <kbd className="hidden sm:inline-flex items-center gap-1 px-1.5 py-0.5 text-[10px] text-muted-foreground bg-white/5 rounded border border-white/10">
                          {cmd.shortcut}
                        </kbd>
                      )}
                      <ArrowRight className={cn("w-3 h-3 transition-opacity", isSelected ? "opacity-100" : "opacity-0")} />
                    </button>
                  )
                })}
              </div>
            ))}

            {flatList.length === 0 && (
              <div className="py-8 text-center text-muted-foreground">
                <p className="text-sm">No results found</p>
              </div>
            )}
          </div>

          {/* Footer */}
          <div className="px-4 py-2.5 border-t border-white/5 flex items-center justify-between text-xs text-muted-foreground">
            <div className="flex items-center gap-3">
              <span className="flex items-center gap-1">
                <kbd className="px-1 py-0.5 bg-white/5 rounded border border-white/10">↑↓</kbd>
                Navigate
              </span>
              <span className="flex items-center gap-1">
                <kbd className="px-1 py-0.5 bg-white/5 rounded border border-white/10">↵</kbd>
                Select
              </span>
            </div>
            <span className="flex items-center gap-1">
              <kbd className="px-1 py-0.5 bg-white/5 rounded border border-white/10">ESC</kbd>
              Close
            </span>
          </div>
        </div>
      </div>
    </div>
  )
}

// ─── Hook ────────────────────────────────────────────────

export function useCommandPalette() {
  const [open, setOpen] = useState(false)

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key === "k") {
        e.preventDefault()
        setOpen((prev) => !prev)
      }
    }

    document.addEventListener("keydown", handleKeyDown)
    return () => document.removeEventListener("keydown", handleKeyDown)
  }, [])

  return { open, setOpen }
}
