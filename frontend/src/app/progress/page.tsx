"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { LoadingPage } from "@/components/ui/loading-spinner"
import { ProgressLayoutFull } from "@/components/ui/progress-layout-full"
import type { TrendPoint, HeatmapDay } from "@/lib/types"

export default function ProgressPage() {
  const router = useRouter()
  const [trends, setTrends] = useState<{ weekly: TrendPoint[]; monthly: TrendPoint[] } | null>(null)
  const [heatmap, setHeatmap] = useState<{ data: HeatmapDay[]; total_active_days: number; current_streak: number; longest_streak: number } | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }

    const load = async () => {
      try {
        const [tr, hm] = await Promise.all([
          api.dashboard.trends(),
          api.dashboard.heatmap(),
        ])
        setTrends(tr)
        setHeatmap(hm)
      } catch (e: unknown) {
        console.error(e)
        const msg = e instanceof Error ? e.message : ""
        if (msg.includes("Invalid token") || msg.includes("401")) {
          localStorage.removeItem("token"); router.push("/login")
        }
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [router])

  if (loading) return <LoadingPage />
  return (
    <ProgressLayoutFull
      activeDays={heatmap?.total_active_days || 0}
      currentStreak={heatmap?.current_streak || 0}
      longestStreak={heatmap?.longest_streak || 0}
      heatmapData={heatmap?.data || []}
      weeklyTrend={trends?.weekly || []}
      monthlyTrend={trends?.monthly || []}
    />
  )
}
