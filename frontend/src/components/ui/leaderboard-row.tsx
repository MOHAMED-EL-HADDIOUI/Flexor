"use client"

import { motion } from "framer-motion"
import { cn, formatScore, getLevelLabel } from "@/lib/utils"

interface LeaderboardRowProps {
  rank: number
  name: string
  avatar?: string | null
  score: number
  level: string
  isCurrentUser?: boolean
  className?: string
}

const rankIcons = ["", "🥇", "🥈", "🥉"]

export function LeaderboardRow({
  rank,
  name,
  avatar,
  score,
  level,
  isCurrentUser = false,
  className,
}: LeaderboardRowProps) {
  return (
    <motion.div
      initial={{ opacity: 0, x: -20 }}
      animate={{ opacity: 1, x: 0 }}
      className={cn(
        "glass-card p-4 flex items-center gap-4",
        rank <= 3 && "glow-border",
        isCurrentUser && "ring-2 ring-purple-500/30",
        className
      )}
    >
      <div className="w-10 text-center text-xl font-bold">
        {rankIcons[rank] || `#${rank}`}
      </div>
      <div className="w-10 h-10 rounded-full bg-white/10 flex items-center justify-center text-sm font-medium">
        {avatar ? (
          <img src={avatar} alt={name} className="w-full h-full rounded-full object-cover" />
        ) : (
          name.charAt(0)
        )}
      </div>
      <div className="flex-1">
        <div className="font-medium">{name}</div>
        <div className="text-xs text-muted-foreground">{getLevelLabel(level)}</div>
      </div>
      <div className="text-right">
        <div className="font-bold text-lg gradient-text">{formatScore(score)}</div>
        <div className="text-xs text-muted-foreground">score</div>
      </div>
    </motion.div>
  )
}
