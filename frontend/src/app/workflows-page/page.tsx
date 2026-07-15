"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { GitBranch, Plus, Play, Pause, CheckCircle } from "lucide-react"

export default function WorkflowsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading workflows...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={GitBranch} title="Workflows" description="Design and manage automated workflows" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">My Workflows</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Workflow
          </button>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {[
            { name: "Daily Standup Summary", status: "active", nodes: 5, lastRun: "2 hours ago" },
            { name: "Code Review Pipeline", status: "active", nodes: 8, lastRun: "30 min ago" },
            { name: "Weekly Report Generator", status: "paused", nodes: 6, lastRun: "3 days ago" },
          ].map((wf, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
              <div className="flex items-center justify-between mb-3">
                <h3 className="text-white font-medium">{wf.name}</h3>
                {wf.status === "active" ? <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-xs flex items-center gap-1"><Play className="h-3 w-3" /> Active</span> : <span className="px-2 py-0.5 bg-amber-500/20 text-amber-400 rounded text-xs flex items-center gap-1"><Pause className="h-3 w-3" /> Paused</span>}
              </div>
              <div className="flex items-center gap-4 text-xs text-slate-400">
                <span>{wf.nodes} nodes</span>
                <span>Last run: {wf.lastRun}</span>
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
