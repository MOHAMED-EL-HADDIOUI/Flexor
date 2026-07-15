"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Cpu, Play, Pause, Check, AlertTriangle } from "lucide-react"

export default function RuntimePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading runtime...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Cpu} title="Agent Runtime" description="Monitor and control agent execution" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">12</div><div className="text-sm text-slate-400">Running</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">847</div><div className="text-sm text-slate-400">Completed Today</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-amber-400">3</div><div className="text-sm text-slate-400">Pending Approval</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-red-400">1</div><div className="text-sm text-slate-400">Failed</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Active Executions</h3>
          <div className="space-y-2">
            {[
              { agent: "Research Agent", task: "Analyze Q3 data", status: "running", progress: 65 },
              { agent: "Documentation Agent", task: "Generate report", status: "running", progress: 30 },
              { agent: "Analytics Agent", task: "Process metrics", status: "pending_approval", progress: 80 },
            ].map((exec, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                {exec.status === "running" ? <Play className="h-4 w-4 text-emerald-400" /> : exec.status === "pending_approval" ? <AlertTriangle className="h-4 w-4 text-amber-400" /> : <Check className="h-4 w-4 text-blue-400" />}
                <div className="flex-1">
                  <div className="text-white text-sm">{exec.agent}: {exec.task}</div>
                  <div className="w-full h-1.5 bg-slate-700 rounded-full mt-1">
                    <div className="h-1.5 bg-purple-500 rounded-full" style={{ width: `${exec.progress}%` }} />
                  </div>
                </div>
                <span className="text-xs text-slate-400">{exec.progress}%</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
