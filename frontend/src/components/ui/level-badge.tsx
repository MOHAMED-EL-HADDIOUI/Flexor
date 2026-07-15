"use client"

import { cn, getLevelLabel, getLevelColor } from "@/lib/utils"
import type { CognitiveLevel } from "@/lib/types"
import { Shield, Compass, Brain, Swords, Crown } from "lucide-react"

interface LevelBadgeProps {
  level: CognitiveLevel
  showLabel?: boolean
  className?: string
}

const levelConfig: Record<CognitiveLevel, { icon: typeof Shield; gradient: string; glow: string }> = {
  beginner: { icon: Shield, gradient: "from-gray-500 to-gray-400", glow: "shadow-gray-500/20" },
  explorer: { icon: Compass, gradient: "from-blue-500 to-cyan-400", glow: "shadow-blue-500/20" },
  thinker: { icon: Brain, gradient: "from-purple-500 to-violet-400", glow: "shadow-purple-500/20" },
  strategist: { icon: Swords, gradient: "from-amber-500 to-yellow-400", glow: "shadow-amber-500/20" },
  mastermind: { icon: Crown, gradient: "from-rose-500 to-pink-400", glow: "shadow-rose-500/20" },
}

export function LevelBadge({ level, showLabel = true, className }: LevelBadgeProps) {
  const config = levelConfig[level] || levelConfig.beginner
  const Icon = config.icon

  return (
    <div
      className={cn(
        "flex items-center gap-2 px-3 py-1.5 rounded-full border border-white/10",
        "bg-gradient-to-r",
        config.gradient,
        "shadow-lg",
        config.glow,
        className
      )}
    >
      <Icon className="w-4 h-4 text-white" />
      {showLabel && (
        <span className="text-sm font-semibold text-white">
          {getLevelLabel(level)}
        </span>
      )}
    </div>
  )
}
