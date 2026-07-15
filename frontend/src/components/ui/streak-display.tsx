"use client"

import { motion } from "framer-motion"
import { Flame } from "lucide-react"
import { cn } from "@/lib/utils"

interface StreakDisplayProps {
  days: number
  showLabel?: boolean
  className?: string
}

export function StreakDisplay({ days, showLabel = true, className }: StreakDisplayProps) {
  const getStreakColor = (d: number) => {
    if (d >= 30) return "text-orange-500"
    if (d >= 14) return "text-orange-400"
    if (d >= 7) return "text-amber-400"
    if (d >= 3) return "text-yellow-400"
    return "text-muted-foreground"
  }

  return (
    <div className={cn("flex items-center gap-2", className)}>
      <motion.div
        animate={days >= 7 ? { scale: [1, 1.2, 1] } : {}}
        transition={{ repeat: Infinity, duration: 2 }}
      >
        <Flame className={cn("w-6 h-6", getStreakColor(days))} />
      </motion.div>
      <div>
        <div className={cn("text-2xl font-bold", getStreakColor(days))}>
          {days}
        </div>
        {showLabel && (
          <div className="text-xs text-muted-foreground">
            {days === 1 ? "day streak" : "day streak"}
          </div>
        )}
      </div>
    </div>
  )
}
