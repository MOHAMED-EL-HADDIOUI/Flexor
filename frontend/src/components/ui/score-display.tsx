"use client"

import { motion } from "framer-motion"
import { cn, formatScore, getScoreColor } from "@/lib/utils"

interface ScoreDisplayProps {
  score: number
  label?: string
  size?: "sm" | "md" | "lg" | "xl"
  showLabel?: boolean
  className?: string
}

const sizeClasses = {
  sm: "text-lg",
  md: "text-2xl",
  lg: "text-3xl",
  xl: "text-5xl",
}

export function ScoreDisplay({
  score,
  label,
  size = "md",
  showLabel = true,
  className,
}: ScoreDisplayProps) {
  return (
    <div className={cn("text-center", className)}>
      <motion.div
        initial={{ scale: 0.5, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        transition={{ type: "spring", stiffness: 200, damping: 15 }}
        className={cn("font-bold", getScoreColor(score), sizeClasses[size])}
      >
        {formatScore(score)}
      </motion.div>
      {showLabel && label && (
        <div className="text-sm text-muted-foreground mt-1">{label}</div>
      )}
    </div>
  )
}
