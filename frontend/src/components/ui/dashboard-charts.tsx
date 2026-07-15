"use client"

import { CognitiveRadar } from "./cognitive-radar"
import { WeeklyTrend } from "./weekly-trend"
import type { RadarData, TrendPoint } from "@/lib/types"

interface DashboardChartsProps {
  radar: RadarData | null
  weeklyTrend: TrendPoint[]
}

export function DashboardCharts({ radar, weeklyTrend }: DashboardChartsProps) {
  return (
    <div className="grid md:grid-cols-2 gap-6 mb-8">
      <CognitiveRadar data={radar} />
      <WeeklyTrend data={weeklyTrend} />
    </div>
  )
}
