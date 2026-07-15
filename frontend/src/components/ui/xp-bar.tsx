"use client"

import { motion } from "framer-motion"
import { cn } from "@/lib/utils"

interface XPBarProps {
  current: number
  next: number
  level: string
  className?: string
}

const levelThresholds: Record<string, number> = {
  beginner: 500,
  explorer: 2000,
  thinker: 5000,
  strategist: 15000,
  mastermind: 999999,
}

const nextLevel: Record<string, string> = {
  beginner: "Explorer",
  explorer: "Thinker",
  thinker: "Strategist",
  strategist: "Mastermind",
  mastermind: "Mastermind",
}

export function XPBar({ current, level, className }: XPBarProps) {
  const threshold = levelThresholds[level] || 500
  const progress = Math.min((current / threshold) * 100, 100)
  const next = nextLevel[level] || "Mastermind"

  return (
    <div className={cn("space-y-2", className)}>
      <div className="flex items-center justify-between text-sm">
        <span className="text-muted-foreground">
          {current.toLocaleString()} / {threshold.toLocaleString()} XP
        </span>
        <span className="text-muted-foreground">
          Next: {next}
        </span>
      </div>
      <div className="w-full h-2 bg-white/5 rounded-full overflow-hidden">
        <motion.div
          initial={{ width: 0 }}
          animate={{ width: `${progress}%` }}
          transition={{ duration: 1, ease: "easeOut" }}
          className="h-full rounded-full bg-gradient-to-r from-purple-500 to-blue-500"
        />
      </div>
    </div>
  )
}
