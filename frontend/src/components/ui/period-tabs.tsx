"use client"

import { cn } from "@/lib/utils"

interface PeriodTabsProps {
  periods: Array<{ value: string; label: string }>
  selected: string
  onChange: (value: string) => void
  className?: string
}

export function PeriodTabs({ periods, selected, onChange, className }: PeriodTabsProps) {
  return (
    <div className={cn("flex gap-2", className)}>
      {periods.map((period) => (
        <button
          key={period.value}
          onClick={() => onChange(period.value)}
          className={cn(
            "px-4 py-2 rounded-lg text-sm font-medium transition-colors",
            selected === period.value
              ? "bg-purple-600 text-white"
              : "bg-white/5 text-muted-foreground hover:bg-white/10"
          )}
        >
          {period.label}
        </button>
      ))}
    </div>
  )
}
