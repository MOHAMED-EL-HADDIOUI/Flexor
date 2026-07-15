"use client"

import { ReportCard } from "./report-card"
import { PageHeader } from "./page-header"
import { FileText } from "lucide-react"
import { Target, Users, Brain, TrendingUp } from "lucide-react"

export function ReportLayoutFull() {
  const weeklyStats = [
    { icon: Target, label: "Avg Score", value: "72.5", change: { value: 5.2, positive: true } },
    { icon: Users, label: "Challenges", value: 12, change: { value: 3, positive: true } },
    { icon: Brain, label: "AI Dependence", value: "35%", change: { value: 8, positive: false } },
    { icon: TrendingUp, label: "Day Streak", value: 14, change: { value: 7, positive: true } },
  ]

  const weeklyInsights = [
    { type: "positive" as const, text: "Your coding skills improved significantly this week. Keep it up!" },
    { type: "negative" as const, text: "Writing scores dipped slightly. Try a writing challenge this week." },
    { type: "neutral" as const, text: "AI dependence is stable. You're in the \"Balanced\" zone." },
  ]

  const monthlyStats = [
    { icon: Target, label: "Avg Score", value: "68.3", change: { value: 12.1, positive: true } },
    { icon: Users, label: "Total Challenges", value: 47 },
    { icon: Brain, label: "Completion Rate", value: "42%" },
    { icon: TrendingUp, label: "Current Level", value: "Thinker" },
  ]

  const monthlyInsights = [
    { type: "positive" as const, text: "Great improvement this month! Your cognitive score increased by 12%." },
    { type: "neutral" as const, text: "You're on track to reach Strategist level next month." },
  ]

  return (
    <>
      <PageHeader title="Reports" icon={FileText} />
      <ReportCard
        title="Weekly Report"
        period="July 7 - July 12, 2026"
        stats={weeklyStats}
        insights={weeklyInsights}
      />
      <div className="mt-6">
        <ReportCard
          title="Monthly Report"
          period="June 2026"
          stats={monthlyStats}
          insights={monthlyInsights}
        />
      </div>
    </>
  )
}
