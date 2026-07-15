"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Workflow, Zap, AlertTriangle, TrendingUp } from "lucide-react"

export default function ProcessIntelligencePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Workflow} title="Process Intelligence" description="Process mining, bottleneck detection, automation" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">15</div><div className="text-sm text-slate-400">Processes</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">4</div><div className="text-sm text-slate-400">Automated</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">320h</div><div className="text-sm text-slate-400">Savings/Month</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">72%</div><div className="text-sm text-slate-400">Avg Efficiency</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Automation Opportunities</h3>
          <div className="space-y-2">
            {[{process:"Invoice Processing",potential:85,savings:"40h/mo"},{process:"Employee Onboarding",potential:70,savings:"25h/mo"},{process:"Customer Support",potential:60,savings:"60h/mo"}].map((p,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Zap className="h-4 w-4 text-purple-400" />
                <div className="flex-1"><div className="text-white text-sm">{p.process}</div><div className="text-slate-400 text-xs">{p.savings} savings</div></div>
                <span className="text-white text-sm">{p.potential}%</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
