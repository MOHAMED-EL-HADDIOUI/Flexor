"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Bell, AlertTriangle, AlertCircle, Info } from "lucide-react"

export default function AlertsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const alerts = [
    { type: "critical", message: "Budget at 90% utilization", time: "2 hours ago" },
    { type: "warning", message: "Project Alpha delivery risk", time: "5 hours ago" },
    { type: "info", message: "Weekly report generated", time: "1 day ago" },
  ]

  const getIcon = (type: string) => {
    if (type === "critical") return <AlertTriangle className="h-4 w-4 text-red-400" />
    if (type === "warning") return <AlertCircle className="h-4 w-4 text-amber-400" />
    return <Info className="h-4 w-4 text-blue-400" />
  }

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading alerts...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Bell} title="Alerts" description="System alerts and notifications" />
      <div className="p-6 max-w-4xl mx-auto">
        <div className="space-y-3">
          {alerts.map((alert, i) => (
            <GlassCard key={i} className="flex items-center gap-3">
              {getIcon(alert.type)}
              <div className="flex-1">
                <div className="text-white text-sm">{alert.message}</div>
                <div className="text-slate-400 text-xs">{alert.time}</div>
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
