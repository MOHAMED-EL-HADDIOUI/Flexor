"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { LoadingPage } from "@/components/ui/loading-spinner"
import { AchievementsLayoutFull } from "@/components/ui/achievements-layout-full"
import type { Achievement, AchievementDefinition } from "@/lib/types"

export default function AchievementsPage() {
  const router = useRouter()
  const [unlocked, setUnlocked] = useState<Achievement[]>([])
  const [available, setAvailable] = useState<AchievementDefinition[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }

    const load = async () => {
      try {
        const [ach, avail] = await Promise.all([
          api.achievements.list(),
          api.achievements.available(),
        ])
        setUnlocked(ach)
        setAvailable(avail)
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
  return <AchievementsLayoutFull unlocked={unlocked} available={available} />
}
