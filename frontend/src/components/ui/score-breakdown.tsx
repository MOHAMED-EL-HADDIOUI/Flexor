"use client"

import { motion } from "framer-motion"
import { Target, Lightbulb, Brain, Zap, Shield } from "lucide-react"
import { cn, formatScore, getScoreColor } from "@/lib/utils"

interface ScoreBreakdownProps {
  accuracy: number
  originality: number
  reasoning: number
  speed: number
  confidence: number
  className?: string
}

const scores = [
  { key: "accuracy", label: "Accuracy", icon: Target, color: "text-blue-400" },
  { key: "originality", label: "Originality", icon: Lightbulb, color: "text-purple-400" },
  { key: "reasoning", label: "Reasoning", icon: Brain, color: "text-amber-400" },
  { key: "speed", label: "Speed", icon: Zap, color: "text-emerald-400" },
  { key: "confidence", label: "Confidence", icon: Shield, color: "text-rose-400" },
]

export function ScoreBreakdown({
  accuracy,
  originality,
  reasoning,
  speed,
  confidence,
  className,
}: ScoreBreakdownProps) {
  const values = { accuracy, originality, reasoning, speed, confidence }

  return (
    <div className={cn("space-y-4", className)}>
      {scores.map((score, i) => (
        <div key={score.key}>
          <div className="flex items-center justify-between mb-1">
            <div className="flex items-center gap-2 text-sm">
              <score.icon className={cn("w-4 h-4", score.color)} />
              {score.label}
            </div>
            <span className={cn("text-sm font-medium", getScoreColor(values[score.key as keyof typeof values]))}>
              {formatScore(values[score.key as keyof typeof values])}
            </span>
          </div>
          <div className="w-full h-2 bg-white/5 rounded-full overflow-hidden">
            <motion.div
              initial={{ width: 0 }}
              animate={{ width: `${values[score.key as keyof typeof values]}%` }}
              transition={{ duration: 1, delay: i * 0.1 }}
              className="h-full rounded-full bg-gradient-to-r from-purple-500 to-blue-500"
            />
          </div>
        </div>
      ))}
    </div>
  )
}
