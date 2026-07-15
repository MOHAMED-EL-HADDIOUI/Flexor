"use client"

import { Calendar } from "lucide-react"
import { LucideIcon } from "lucide-react"
import { cn } from "@/lib/utils"
import { StatCard } from "./stat-card"
import { InsightList } from "./insight-list"

interface ReportCardProps {
  title: string
  period: string
  stats: Array<{
    icon: LucideIcon
    label: string
    value: string | number
    change?: { value: number; positive: boolean }
  }>
  insights: Array<{
    type: "positive" | "negative" | "neutral"
    text: string
  }>
  className?: string
}

export function ReportCard({ title, period, stats, insights, className }: ReportCardProps) {
  return (
    <div className={cn("glass-card p-6", className)}>
      <div className="flex items-center justify-between mb-4">
        <div>
          <h2 className="text-xl font-semibold">{title}</h2>
          <p className="text-sm text-muted-foreground flex items-center gap-2">
            <Calendar className="w-4 h-4" />
            {period}
          </p>
        </div>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
        {stats.map((stat, i) => (
          <StatCard key={i} {...stat} />
        ))}
      </div>

      <div className="space-y-3">
        <h3 className="font-medium text-sm">Key Insights</h3>
        <InsightList insights={insights} />
      </div>
    </div>
  )
}
