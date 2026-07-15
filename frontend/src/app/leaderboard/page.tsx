"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { LoadingPage } from "@/components/ui/loading-spinner"
import { LeaderboardLayoutFull } from "@/components/ui/leaderboard-layout-full"
import type { LeaderboardResponse } from "@/lib/types"

export default function LeaderboardPage() {
  const router = useRouter()
  const [period, setPeriod] = useState("weekly")
  const [data, setData] = useState<LeaderboardResponse | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }

    const load = async () => {
      setLoading(true)
      try {
        const result = await api.leaderboard.get(period)
        setData(result)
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
  }, [period, router])

  if (loading) return <LoadingPage />
  return (
    <LeaderboardLayoutFull
      period={period}
      entries={data?.entries || []}
      userRank={data?.user_rank || null}
      onPeriodChange={setPeriod}
    />
  )
}
