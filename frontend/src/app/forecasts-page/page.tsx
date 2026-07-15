"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { TrendingUp, Calendar, AlertTriangle, CheckCircle } from "lucide-react"

export default function ForecastsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading forecasts...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={TrendingUp} title="Forecasts" description="Predictive analytics and planning" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-3 flex items-center gap-2"><Calendar className="h-5 w-5 text-purple-400" /> Project Completion</h3>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between"><span className="text-slate-400">Project Alpha</span><span className="text-emerald-400">On track — 3 days</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Project Beta</span><span className="text-amber-400">At risk — 5 days</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Project Gamma</span><span className="text-emerald-400">On track — 2 days</span></div>
            </div>
          </GlassCard>

          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-3 flex items-center gap-2"><TrendingUp className="h-5 w-5 text-emerald-400" /> Workload Forecast</h3>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between"><span className="text-slate-400">Next Week</span><span className="text-white">42 tasks</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Capacity</span><span className="text-emerald-400">85% utilized</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Recommendation</span><span className="text-white">Balanced</span></div>
            </div>
          </GlassCard>

          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-3 flex items-center gap-2"><AlertTriangle className="h-5 w-5 text-amber-400" /> Delivery Risks</h3>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between"><span className="text-slate-400">Projects at Risk</span><span className="text-amber-400">2</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Overdue Milestones</span><span className="text-red-400">1</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Risk Score</span><span className="text-white">0.35</span></div>
            </div>
          </GlassCard>

          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-3 flex items-center gap-2"><CheckCircle className="h-5 w-5 text-blue-400" /> Budget Forecast</h3>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between"><span className="text-slate-400">Monthly Budget</span><span className="text-white">$10,000</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Spent</span><span className="text-white">$6,500</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Burn Date</span><span className="text-emerald-400">Dec 28</span></div>
            </div>
          </GlassCard>
        </div>
      </div>
    </AppLayout>
  )
}
