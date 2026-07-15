"use client"

import { motion } from "framer-motion"
import { Target, TrendingUp, Flame, Zap } from "lucide-react"
import { cn, formatScore, getScoreColor, getLevelLabel, getLevelColor } from "@/lib/utils"
import type { CognitiveLevel } from "@/lib/types"

interface ScoreCardsProps {
  todayScore: number
  weeklyScore: number
  streakDays: number
  cognitiveScore: number
  level: CognitiveLevel
  className?: string
}

export function ScoreCards({
  todayScore,
  weeklyScore,
  streakDays,
  cognitiveScore,
  level,
  className,
}: ScoreCardsProps) {
  const cards = [
    {
      icon: Target,
      label: "Today's Score",
      value: formatScore(todayScore),
      color: getScoreColor(todayScore),
      gradient: "from-purple-500/20 to-blue-500/20",
      iconColor: "text-purple-400",
    },
    {
      icon: TrendingUp,
      label: "Weekly Score",
      value: formatScore(weeklyScore),
      color: getScoreColor(weeklyScore),
      gradient: "from-blue-500/20 to-cyan-500/20",
      iconColor: "text-blue-400",
    },
    {
      icon: Flame,
      label: "Current Streak",
      value: `${streakDays} days`,
      color: "text-orange-400",
      gradient: "from-orange-500/20 to-red-500/20",
      iconColor: "text-orange-400",
    },
    {
      icon: Zap,
      label: "Cognitive Score",
      value: formatScore(cognitiveScore),
      color: getScoreColor(cognitiveScore),
      gradient: "from-cyan-500/20 to-green-500/20",
      iconColor: "text-cyan-400",
      sub: <div className={`text-xs font-medium mt-1 ${getLevelColor(level)}`}>{getLevelLabel(level)}</div>,
    },
  ]

  return (
    <div className={cn("grid grid-cols-2 md:grid-cols-4 gap-4", className)}>
      {cards.map((card, i) => (
        <motion.div
          key={card.label}
          initial={{ opacity: 0, y: 20, rotateX: -10 }}
          animate={{ opacity: 1, y: 0, rotateX: 0 }}
          transition={{ delay: i * 0.1, duration: 0.5 }}
          className="card-3d"
        >
          <div className={cn("card-3d-inner p-5 bg-gradient-to-br", card.gradient)}>
            <div className="flex items-center gap-2 text-muted-foreground text-sm mb-3">
              <div className={cn("p-2 rounded-lg bg-white/10", card.iconColor)}>
                <card.icon className="w-4 h-4" />
              </div>
              {card.label}
            </div>
            <div className={cn("text-3xl font-bold stat-value", card.color)}>
              {card.value}
            </div>
            {card.sub}
          </div>
        </motion.div>
      ))}
    </div>
  )
}
