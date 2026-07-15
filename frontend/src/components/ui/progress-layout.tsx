"use client"

import { StreakStats } from "./streak-stats"
import { ActivityHeatmap } from "./activity-heatmap"
import { TrendCharts } from "./trend-charts"

interface HeatmapDay {
  date: string
  count: number
  level: number
}

interface TrendPoint {
  date: string
  score: number
  challenges: number
}

interface ProgressLayoutProps {
  activeDays: number
  currentStreak: number
  longestStreak: number
  heatmapData: HeatmapDay[]
  weeklyTrend: TrendPoint[]
  monthlyTrend: TrendPoint[]
}

export function ProgressLayout({
  activeDays,
  currentStreak,
  longestStreak,
  heatmapData,
  weeklyTrend,
  monthlyTrend,
}: ProgressLayoutProps) {
  return (
    <>
      <StreakStats
        activeDays={activeDays}
        currentStreak={currentStreak}
        longestStreak={longestStreak}
      />

      <ActivityHeatmap
        data={heatmapData}
        totalActiveDays={activeDays}
        longestStreak={longestStreak}
      />

      <div className="mt-8">
        <TrendCharts weekly={weeklyTrend} monthly={monthlyTrend} />
      </div>
    </>
  )
}
