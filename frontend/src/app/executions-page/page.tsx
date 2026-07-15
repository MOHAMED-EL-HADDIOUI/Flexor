"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Activity, Check, X, Clock } from "lucide-react"

export default function ExecutionsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading executions...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Activity} title="Executions" description="View execution history and logs" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="space-y-2">
          {[
            { id: "exec_001", task: "Generate Q3 Report", agent: "Documentation Agent", status: "completed", duration: "4m 32s", time: "2 hours ago" },
            { id: "exec_002", task: "Analyze User Metrics", agent: "Analytics Agent", status: "completed", duration: "2m 15s", time: "3 hours ago" },
            { id: "exec_003", task: "Research Competitors", agent: "Research Agent", status: "failed", duration: "1m 45s", time: "5 hours ago" },
            { id: "exec_004", task: "Review Code Changes", agent: "Coding Agent", status: "completed", duration: "3m 20s", time: "1 day ago" },
          ].map((exec, i) => (
            <GlassCard key={i} className="flex items-center gap-4">
              {exec.status === "completed" ? <Check className="h-5 w-5 text-emerald-400" /> : <X className="h-5 w-5 text-red-400" />}
              <div className="flex-1">
                <div className="text-white font-medium">{exec.task}</div>
                <div className="text-slate-400 text-xs">{exec.agent} • {exec.duration} • {exec.time}</div>
              </div>
              <span className={`px-2 py-0.5 rounded text-xs ${exec.status === "completed" ? "bg-emerald-500/20 text-emerald-400" : "bg-red-500/20 text-red-400"}`}>{exec.status}</span>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
