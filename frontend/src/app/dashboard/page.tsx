"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { LoadingPage } from "@/components/ui/loading-spinner"
import { DashboardLayoutFull } from "@/components/ui/dashboard-layout-full"
import type { DashboardOverview, RadarData, TrendPoint, HeatmapDay } from "@/lib/types"

export default function DashboardPage() {
  const router = useRouter()
  const [overview, setOverview] = useState<DashboardOverview | null>(null)
  const [radar, setRadar] = useState<RadarData | null>(null)
  const [trends, setTrends] = useState<{ weekly: TrendPoint[]; monthly: TrendPoint[] } | null>(null)
  const [heatmap, setHeatmap] = useState<{ data: HeatmapDay[]; total_active_days: number; longest_streak: number } | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }

    const load = async () => {
      try {
        const [ov, rd, tr, hm] = await Promise.all([
          api.dashboard.overview(),
          api.dashboard.radar(),
          api.dashboard.trends(),
          api.dashboard.heatmap(),
        ])
        setOverview(ov)
        setRadar(rd)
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

  if (!overview) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="glass-card p-8 text-center">
          <p className="text-muted-foreground">Unable to load dashboard data.</p>
          <button onClick={() => router.push("/login")} className="mt-4 px-4 py-2 bg-purple-600 hover:bg-purple-700 rounded-lg text-sm">
            Go to Login
          </button>
        </div>
      </div>
    )
  }

  return (
    <DashboardLayoutFull
      overview={overview}
      radar={radar}
      weeklyTrend={trends?.weekly || []}
      heatmapData={heatmap?.data || []}
      totalActiveDays={heatmap?.total_active_days || 0}
      longestStreak={heatmap?.longest_streak || 0}
    />
  )
}
