"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { LoadingPage } from "@/components/ui/loading-spinner"
import { AdminLayoutFull } from "@/components/ui/admin-layout-full"
import type { AdminAnalytics, AdminUser } from "@/lib/types"

export default function AdminPage() {
  const router = useRouter()
  const [analytics, setAnalytics] = useState<AdminAnalytics | null>(null)
  const [users, setUsers] = useState<AdminUser[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }

    const load = async () => {
      try {
        const [an, us] = await Promise.all([
          api.admin.analytics(),
          api.admin.users(),
        ])
        setAnalytics(an)
        setUsers(us.users || [])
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
    <AdminLayoutFull
      analytics={analytics || { total_users: 0, total_challenges: 0, total_attempts: 0, average_score: 0, average_dependence: 0 }}
      users={users}
    />
  )
}
