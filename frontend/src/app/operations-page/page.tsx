"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Activity, AlertTriangle, Check, TrendingUp } from "lucide-react"

export default function OperationsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading operations...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Activity} title="AI Operations Center" description="Monitor and manage AI operations" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">150</div><div className="text-sm text-slate-400">Throughput/hr</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">1.2s</div><div className="text-sm text-slate-400">Avg Latency</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">98.5%</div><div className="text-sm text-slate-400">Success Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-amber-400">2</div><div className="text-sm text-slate-400">Incidents</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Recent Activity</h3>
          <div className="space-y-2">
            {[
              { type: "success", message: "Research workflow completed", time: "5 min ago" },
              { type: "success", message: "Document generation finished", time: "15 min ago" },
              { type: "warning", message: "High latency detected on Node 3", time: "1 hour ago" },
            ].map((event, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                {event.type === "success" ? <Check className="h-4 w-4 text-emerald-400" /> : <AlertTriangle className="h-4 w-4 text-amber-400" />}
                <span className="text-white text-sm flex-1">{event.message}</span>
                <span className="text-xs text-slate-400">{event.time}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
