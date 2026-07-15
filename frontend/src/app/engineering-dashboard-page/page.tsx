"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { BarChart3, TrendingUp, Zap, CheckCircle } from "lucide-react"

export default function EngineeringDashboardPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading engineering dashboard...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={BarChart3} title="Engineering Dashboard" description="DORA metrics, velocity, code quality" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">Daily</div><div className="text-sm text-slate-400">Deployment Frequency</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">2 days</div><div className="text-sm text-slate-400">Lead Time</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">30 min</div><div className="text-sm text-slate-400">MTTR</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">5%</div><div className="text-sm text-slate-400">Change Failure Rate</div></GlassCard>
        </div>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-4">Code Quality</h3>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between"><span className="text-slate-400">Test Coverage</span><span className="text-white">85%</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Code Complexity</span><span className="text-white">3.2</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Duplication Rate</span><span className="text-white">5.2%</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Quality Score</span><span className="text-emerald-400">78/100</span></div>
            </div>
          </GlassCard>
          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-4">Technical Debt</h3>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between"><span className="text-slate-400">Total Debt</span><span className="text-white">120 hours</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Code Smells</span><span className="text-white">45</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Bugs</span><span className="text-white">15</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Trend</span><span className="text-emerald-400">Decreasing</span></div>
            </div>
          </GlassCard>
        </div>
      </div>
    </AppLayout>
  )
}
