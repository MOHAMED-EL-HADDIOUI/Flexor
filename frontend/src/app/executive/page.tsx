"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { BarChart3, TrendingUp, Users, Zap, Brain, Target } from "lucide-react"

export default function ExecutivePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const kpis = [
    { name: "Productivity", value: "78%", target: "85%", icon: TrendingUp, color: "text-emerald-400" },
    { name: "AI Adoption", value: "65%", target: "80%", icon: Brain, color: "text-purple-400" },
    { name: "Active Users", value: "142", target: "150", icon: Users, color: "text-blue-400" },
    { name: "Knowledge Items", value: "1,247", target: "1,500", icon: Target, color: "text-amber-400" },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading executive dashboard...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={BarChart3} title="Executive Dashboard" description="Organization intelligence overview" />
      <div className="p-6 max-w-7xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
          {kpis.map((kpi, i) => (
            <GlassCard key={i}>
              <div className="flex items-center gap-3 mb-3">
                <kpi.icon className={`h-5 w-5 ${kpi.color}`} />
                <span className="text-sm text-slate-400">{kpi.name}</span>
              </div>
              <div className="text-2xl font-bold text-white">{kpi.value}</div>
              <div className="text-xs text-slate-500">Target: {kpi.target}</div>
            </GlassCard>
          ))}
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-4">Productivity Trends</h3>
            <div className="space-y-2">
              {["Engineering", "Product", "Design", "Marketing"].map((dept, i) => (
                <div key={i} className="flex items-center gap-3">
                  <span className="text-sm text-slate-400 w-24">{dept}</span>
                  <div className="flex-1 h-2 bg-slate-800 rounded-full">
                    <div className="h-2 bg-purple-500 rounded-full" style={{ width: `${70 + i * 5}%` }} />
                  </div>
                  <span className="text-sm text-white">{70 + i * 5}%</span>
                </div>
              ))}
            </div>
          </GlassCard>

          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-4">AI Usage</h3>
            <div className="space-y-3">
              <div className="flex justify-between text-sm"><span className="text-slate-400">Daily AI Calls</span><span className="text-white">150</span></div>
              <div className="flex justify-between text-sm"><span className="text-slate-400">Weekly Trend</span><span className="text-emerald-400">+15%</span></div>
              <div className="flex justify-between text-sm"><span className="text-slate-400">Cost This Month</span><span className="text-white">$245</span></div>
              <div className="flex justify-between text-sm"><span className="text-slate-400">Top Use Case</span><span className="text-white">Code Review</span></div>
            </div>
          </GlassCard>
        </div>
      </div>
    </AppLayout>
  )
}
