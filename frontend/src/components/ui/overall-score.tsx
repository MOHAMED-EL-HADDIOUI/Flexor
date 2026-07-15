"use client"

import { motion } from "framer-motion"
import { cn, formatScore, getScoreColor } from "@/lib/utils"

interface OverallScoreProps {
  score: number
  className?: string
}

export function OverallScore({ score, className }: OverallScoreProps) {
  return (
    <div className={cn("text-center mb-12", className)}>
      <motion.div
        initial={{ scale: 0.5, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        transition={{ type: "spring", stiffness: 200, damping: 15 }}
        className="glass-card p-8 glow-border inline-block"
      >
        <div className="text-sm text-muted-foreground mb-2">Overall Score</div>
        <div className={cn("text-6xl font-bold", getScoreColor(score))}>
          {formatScore(score)}
        </div>
        <div className="text-sm text-muted-foreground mt-2">out of 100</div>
      </motion.div>
    </div>
  )
}
