"use client"

import { Award } from "lucide-react"
import { cn } from "@/lib/utils"

interface UserRankProps {
  rank: number
  className?: string
}

export function UserRank({ rank, className }: UserRankProps) {
  return (
    <div className={cn("glass-card p-4 mb-6 glow-border", className)}>
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-full bg-purple-500/20 flex items-center justify-center font-bold text-purple-400">
            #{rank}
          </div>
          <div>
            <div className="font-medium">Your Rank</div>
            <div className="text-sm text-muted-foreground">Keep climbing!</div>
          </div>
        </div>
        <Award className="w-6 h-6 text-purple-400" />
      </div>
    </div>
  )
}
