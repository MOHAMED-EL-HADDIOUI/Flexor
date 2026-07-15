"use client"

import { TrendingUp, TrendingDown } from "lucide-react"
import { cn } from "@/lib/utils"

interface TeamAlertProps {
  type: "positive" | "negative"
  title: string
  description: string
  className?: string
}

export function TeamAlert({ type, title, description, className }: TeamAlertProps) {
  return (
    <div
      className={cn(
        "flex items-center gap-3 p-3 rounded-lg",
        type === "positive"
          ? "bg-emerald-500/10 border border-emerald-500/20"
          : "bg-yellow-500/10 border border-yellow-500/20",
        className
      )}
    >
      {type === "positive" ? (
        <TrendingUp className="w-5 h-5 text-emerald-400" />
      ) : (
        <TrendingDown className="w-5 h-5 text-yellow-400" />
      )}
      <div>
        <div className={cn(
          "text-sm font-medium",
          type === "positive" ? "text-emerald-400" : "text-yellow-400"
        )}>
          {title}
        </div>
        <div className="text-xs text-muted-foreground">{description}</div>
      </div>
    </div>
  )
}
