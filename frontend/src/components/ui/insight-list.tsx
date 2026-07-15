"use client"

import { TrendingUp, TrendingDown, Minus } from "lucide-react"
import { cn } from "@/lib/utils"

interface Insight {
  type: "positive" | "negative" | "neutral"
  text: string
}

interface InsightListProps {
  insights: Insight[]
  className?: string
}

const icons = {
  positive: TrendingUp,
  negative: TrendingDown,
  neutral: Minus,
}

const colors = {
  positive: "text-emerald-400",
  negative: "text-yellow-400",
  neutral: "text-blue-400",
}

export function InsightList({ insights, className }: InsightListProps) {
  return (
    <div className={cn("space-y-3", className)}>
      {insights.map((insight, i) => {
        const Icon = icons[insight.type]
        return (
          <div key={i} className="flex items-start gap-2">
            <Icon className={cn("w-4 h-4 mt-0.5 shrink-0", colors[insight.type])} />
            <span className="text-sm text-muted-foreground">{insight.text}</span>
          </div>
        )
      })}
    </div>
  )
}
