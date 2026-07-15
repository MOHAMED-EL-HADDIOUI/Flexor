"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Users, Check, AlertTriangle } from "lucide-react"

export default function FleetPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading fleet...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Users} title="Agent Fleet" description="Monitor and manage agent fleet" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-white">24</div><div className="text-sm text-slate-400">Total Agents</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">20</div><div className="text-sm text-slate-400">Active</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-slate-400">3</div><div className="text-sm text-slate-400">Idle</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-red-400">1</div><div className="text-sm text-slate-400">Failed</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Fleet Status</h3>
          <div className="space-y-2">
            {[
              { name: "Research Agent", type: "research", status: "active", node: "Node 1" },
              { name: "Documentation Agent", type: "documentation", status: "active", node: "Node 2" },
              { name: "Analytics Agent", type: "analytics", status: "idle", node: "Node 1" },
              { name: "Coding Agent", type: "coding", status: "active", node: "Node 3" },
            ].map((agent, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                {agent.status === "active" ? <Check className="h-4 w-4 text-emerald-400" /> : <AlertTriangle className="h-4 w-4 text-slate-400" />}
                <div className="flex-1">
                  <div className="text-white text-sm">{agent.name}</div>
                  <div className="text-slate-400 text-xs">Type: {agent.type} • Node: {agent.node}</div>
                </div>
                <span className={`px-2 py-0.5 rounded text-xs ${agent.status === "active" ? "bg-emerald-500/20 text-emerald-400" : "bg-slate-700 text-slate-400"}`}>{agent.status}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
