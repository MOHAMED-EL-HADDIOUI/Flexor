"use client"

import { Clock, Target, Check, X } from "lucide-react"
import { cn } from "@/lib/utils"

interface ResultStatsProps {
  timeTaken: number
  usedAIHint: boolean
  wordCount: number
  className?: string
}

export function ResultStats({ timeTaken, usedAIHint, wordCount, className }: ResultStatsProps) {
  return (
    <div className={cn("grid grid-cols-3 gap-4", className)}>
      <div className="glass-card p-4 text-center">
        <Clock className="w-5 h-5 text-muted-foreground mx-auto mb-1" />
        <div className="text-lg font-bold">{timeTaken}s</div>
        <div className="text-xs text-muted-foreground">Time Taken</div>
      </div>
      <div className="glass-card p-4 text-center">
        {usedAIHint ? (
          <X className="w-5 h-5 text-red-400 mx-auto mb-1" />
        ) : (
          <Check className="w-5 h-5 text-emerald-400 mx-auto mb-1" />
        )}
        <div className="text-lg font-bold">{usedAIHint ? "Yes" : "No"}</div>
        <div className="text-xs text-muted-foreground">AI Hint Used</div>
      </div>
      <div className="glass-card p-4 text-center">
        <Target className="w-5 h-5 text-muted-foreground mx-auto mb-1" />
        <div className="text-lg font-bold">{wordCount}</div>
        <div className="text-xs text-muted-foreground">Words Written</div>
      </div>
    </div>
  )
}
