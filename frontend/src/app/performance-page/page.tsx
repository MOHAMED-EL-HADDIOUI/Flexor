"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { TrendingUp, Zap, Clock, DollarSign } from "lucide-react"

export default function PerformancePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading performance...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={TrendingUp} title="AI Performance Analytics" description="Monitor AI performance and optimization" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="flex items-center gap-2 mb-2"><Zap className="h-4 w-4 text-purple-400" /><span className="text-sm text-slate-400">Throughput</span></div><div className="text-2xl font-bold text-white">150/hr</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><Clock className="h-4 w-4 text-blue-400" /><span className="text-sm text-slate-400">Avg Latency</span></div><div className="text-2xl font-bold text-white">1.2s</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><DollarSign className="h-4 w-4 text-emerald-400" /><span className="text-sm text-slate-400">Cost/Workflow</span></div><div className="text-2xl font-bold text-white">$0.05</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><TrendingUp className="h-4 w-4 text-amber-400" /><span className="text-sm text-slate-400">Success Rate</span></div><div className="text-2xl font-bold text-white">98.5%</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Performance Trends</h3>
          <div className="space-y-2">
            {["Latency", "Throughput", "Cost", "Success Rate"].map((metric, i) => (
              <div key={i} className="flex items-center gap-3">
                <span className="text-sm text-slate-400 w-24">{metric}</span>
                <div className="flex-1 h-2 bg-slate-800 rounded-full">
                  <div className="h-2 bg-purple-500 rounded-full" style={{ width: `${70 + i * 5}%` }} />
                </div>
                <span className="text-sm text-white">{70 + i * 5}%</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
