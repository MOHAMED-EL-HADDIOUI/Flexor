"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Activity, TrendingUp, AlertTriangle, Search } from "lucide-react"

export default function ObservabilityPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Activity} title="Observability Intelligence" description="Metrics, traces, logs with AI analysis" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">5</div><div className="text-sm text-slate-400">Integrations</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">1.2M</div><div className="text-sm text-slate-400">Metrics/min</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">2.3GB</div><div className="text-sm text-slate-400">Logs/day</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">10K</div><div className="text-sm text-slate-400">Traces/day</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Integrations</h3>
          <div className="space-y-2">
            {[{name:"Prometheus",type:"Metrics",status:"connected"},{name:"Grafana",type:"Dashboards",status:"connected"},{name:"OpenTelemetry",type:"Traces",status:"connected"},{name:"Loki",type:"Logs",status:"connected"},{name:"Jaeger",type:"Distributed Tracing",status:"connected"}].map((int,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Activity className="h-4 w-4 text-purple-400" />
                <div className="flex-1"><div className="text-white text-sm">{int.name}</div><div className="text-slate-400 text-xs">{int.type}</div></div>
                <span className="text-emerald-400 text-xs">{int.status}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
