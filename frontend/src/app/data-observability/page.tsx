"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Activity, Check, AlertTriangle, Clock } from "lucide-react"

export default function DataObservabilityPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading data observability...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Activity} title="Data Observability" description="Monitor data pipelines and health" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="flex items-center gap-2 mb-2"><Check className="h-4 w-4 text-emerald-400" /><span className="text-sm text-slate-400">Pipeline Health</span></div><div className="text-lg font-bold text-emerald-400">Healthy</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><Clock className="h-4 w-4 text-blue-400" /><span className="text-sm text-slate-400">Avg Latency</span></div><div className="text-lg font-bold text-white">1.2s</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><Activity className="h-4 w-4 text-purple-400" /><span className="text-sm text-slate-400">Freshness</span></div><div className="text-lg font-bold text-white">93%</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><AlertTriangle className="h-4 w-4 text-amber-400" /><span className="text-sm text-slate-400">SLA Compliance</span></div><div className="text-lg font-bold text-white">90%</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Pipeline Status</h3>
          <div className="space-y-2">
            {["CRM Sync", "Analytics Import", "Vector Indexing", "Data Quality Check"].map((pipe, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Check className="h-4 w-4 text-emerald-400" />
                <span className="text-white text-sm flex-1">{pipe}</span>
                <span className="text-xs text-emerald-400">Running</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
