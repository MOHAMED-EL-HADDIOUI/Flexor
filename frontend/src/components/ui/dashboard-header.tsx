"use client"

import Link from "next/link"
import { Brain, Settings, Sparkles } from "lucide-react"
import { LevelBadge } from "./level-badge"
import type { CognitiveLevel } from "@/lib/types"

interface DashboardHeaderProps {
  level: CognitiveLevel
  xp: number
}

export function DashboardHeader({ level, xp }: DashboardHeaderProps) {
  return (
    <header className="border-b border-white/5 px-6 py-4">
      <div className="max-w-7xl mx-auto flex items-center justify-between">
        {/* Logo */}
        <Link href="/dashboard" className="flex items-center gap-2 group">
          <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-purple-500 to-blue-500 flex items-center justify-center shadow-lg shadow-purple-500/25 group-hover:shadow-purple-500/40 transition-shadow">
            <Brain className="w-4 h-4 text-white" />
          </div>
          <span className="font-bold">Flexor</span>
        </Link>

        {/* Navigation */}
        <nav className="hidden md:flex items-center gap-1">
          <Link href="/challenges" className="px-4 py-2 rounded-lg text-sm text-muted-foreground hover:text-foreground hover:bg-white/5 transition-all">
            Challenges
          </Link>
          <Link href="/progress" className="px-4 py-2 rounded-lg text-sm text-muted-foreground hover:text-foreground hover:bg-white/5 transition-all">
            Progress
          </Link>
          <Link href="/achievements" className="px-4 py-2 rounded-lg text-sm text-muted-foreground hover:text-foreground hover:bg-white/5 transition-all">
            Achievements
          </Link>
          <Link href="/leaderboard" className="px-4 py-2 rounded-lg text-sm text-muted-foreground hover:text-foreground hover:bg-white/5 transition-all">
            Leaderboard
          </Link>
        </nav>

        {/* Right side */}
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-white/5 border border-white/10">
            <Sparkles className="w-4 h-4 text-purple-400" />
            <span className="text-sm font-medium stat-value">{xp.toLocaleString()} XP</span>
          </div>
          <LevelBadge level={level} />
          <Link
            href="/settings"
            className="p-2 hover:bg-white/10 rounded-lg transition-colors"
          >
            <Settings className="w-5 h-5" />
          </Link>
        </div>
      </div>
    </header>
  )
}
