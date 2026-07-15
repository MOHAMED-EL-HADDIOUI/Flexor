"use client"

import { ScoreCards } from "./score-cards"
import { AIMeter } from "./ai-meter"
import { DashboardCharts } from "./dashboard-charts"
import { ActivityHeatmap } from "./activity-heatmap"
import { QuickStart } from "./quick-start"
import type { DashboardOverview, RadarData, TrendPoint, HeatmapDay } from "@/lib/types"

interface DashboardLayoutProps {
  overview: DashboardOverview
  radar: RadarData | null
  weeklyTrend: TrendPoint[]
  heatmapData: HeatmapDay[]
  totalActiveDays: number
  longestStreak: number
}

export function DashboardLayout({
  overview,
  radar,
  weeklyTrend,
  heatmapData,
  totalActiveDays,
  longestStreak,
}: DashboardLayoutProps) {
  return (
    <>
      <ScoreCards
        todayScore={overview.today_score}
        weeklyScore={overview.weekly_score}
        streakDays={overview.streak_days}
        cognitiveScore={overview.cognitive_score}
        level={overview.level}
      />

      <div className="mt-8">
        <AIMeter
          score={overview.ai_dependence_score}
          label={overview.ai_dependence_label}
        />
      </div>

      <div className="mt-8">
        <DashboardCharts radar={radar} weeklyTrend={weeklyTrend} />
      </div>

      <div className="mt-8">
        <ActivityHeatmap
          data={heatmapData}
          totalActiveDays={totalActiveDays}
          longestStreak={longestStreak}
        />
      </div>

      <div className="mt-8">
        <QuickStart />
      </div>
    </>
  )
}
