"use client"

import { AlertTriangle } from "lucide-react"
import { cn } from "@/lib/utils"

interface TimerWarningProps {
  type: "warning" | "critical"
  className?: string
}

export function TimerWarning({ type, className }: TimerWarningProps) {
  return (
    <div
      className={cn(
        "mb-6 p-4 rounded-lg flex items-center gap-3",
        type === "warning"
          ? "bg-yellow-500/10 border border-yellow-500/20"
          : "bg-red-500/10 border border-red-500/20",
        className
      )}
    >
      <AlertTriangle className={cn("w-5 h-5", type === "warning" ? "text-yellow-400" : "text-red-400")} />
      <div>
        <div className={cn("font-medium", type === "warning" ? "text-yellow-400" : "text-red-400")}>
          {type === "warning" ? "Time is running out!" : "Time's up!"}
        </div>
        <div className="text-sm text-muted-foreground">
          {type === "warning" ? "Less than 1 minute remaining" : "Submit your answer now"}
        </div>
      </div>
    </div>
  )
}
