"use client"

import { DashboardHeader } from "./dashboard-header"
import { ScoreCards } from "./score-cards"
import { AIMeter } from "./ai-meter"
import { DashboardCharts } from "./dashboard-charts"
import { ActivityHeatmap } from "./activity-heatmap"
import { QuickStart } from "./quick-start"
import type { DashboardOverview, RadarData, TrendPoint, HeatmapDay } from "@/lib/types"

interface DashboardLayoutFullProps {
  overview: DashboardOverview
  radar: RadarData | null
  weeklyTrend: TrendPoint[]
  heatmapData: HeatmapDay[]
  totalActiveDays: number
  longestStreak: number
}

export function DashboardLayoutFull({
  overview,
  radar,
  weeklyTrend,
  heatmapData,
  totalActiveDays,
  longestStreak,
}: DashboardLayoutFullProps) {
  return (
    <>
      <DashboardHeader level={overview.level} xp={overview.xp} />

      <main className="max-w-7xl mx-auto px-6 py-8 mesh-bg min-h-screen">
        {/* Welcome section */}
        <div className="mb-8 animate-fade-in-up">
          <h1 className="text-3xl font-bold mb-2">
            Welcome back, <span className="gradient-text-animated">Champion</span>
          </h1>
          <p className="text-muted-foreground">Keep your mental streak going. You&apos;re doing great!</p>
        </div>

        {/* Score cards with 3D effect */}
        <div className="stagger-children">
          <ScoreCards
            todayScore={overview.today_score}
            weeklyScore={overview.weekly_score}
            streakDays={overview.streak_days}
            cognitiveScore={overview.cognitive_score}
            level={overview.level}
          />
        </div>

        {/* AI Dependence Meter */}
        <div className="mt-8 animate-fade-in-up" style={{ animationDelay: "200ms" }}>
          <AIMeter
            score={overview.ai_dependence_score}
            label={overview.ai_dependence_label}
          />
        </div>

        {/* Charts section */}
        <div className="mt-8 animate-fade-in-up" style={{ animationDelay: "300ms" }}>
          <DashboardCharts radar={radar} weeklyTrend={weeklyTrend} />
        </div>

        {/* Heatmap */}
        <div className="mt-8 animate-fade-in-up" style={{ animationDelay: "400ms" }}>
          <ActivityHeatmap
            data={heatmapData}
            totalActiveDays={totalActiveDays}
            longestStreak={longestStreak}
          />
        </div>

        {/* Quick start */}
        <div className="mt-8 animate-fade-in-up" style={{ animationDelay: "500ms" }}>
          <QuickStart />
        </div>
      </main>
    </>
  )
}
