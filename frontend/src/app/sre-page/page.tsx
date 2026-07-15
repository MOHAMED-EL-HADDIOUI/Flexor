"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { AlertTriangle, Check, Clock, Shield } from "lucide-react"

export default function SrePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={AlertTriangle} title="Site Reliability Engineering" description="SLOs, error budgets, incidents, chaos" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">99.95%</div><div className="text-sm text-slate-400">Uptime SLA</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">99.5%</div><div className="text-sm text-slate-400">Error Budget Left</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">0</div><div className="text-sm text-slate-400">Open Incidents</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">5</div><div className="text-sm text-slate-400">SLOs Defined</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">SLO Status</h3>
          <div className="space-y-2">
            {[{slo:"Availability",target:"99.95%",current:"99.97%",status:"healthy"},{slo:"Latency P99",target:"<200ms",current:"180ms",status:"healthy"},{slo:"Error Rate",target:"<0.5%",current:"0.3%",status:"healthy"},{slo:"Throughput",target:">1000rps",current:"1250rps",status:"healthy"}].map((s,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Check className="h-4 w-4 text-emerald-400" />
                <div className="flex-1"><div className="text-white text-sm">{s.slo}</div><div className="text-slate-400 text-xs">Target: {s.target} | Current: {s.current}</div></div>
                <span className="text-emerald-400 text-xs">{s.status}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
