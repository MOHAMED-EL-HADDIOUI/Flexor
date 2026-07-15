"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Server, Check, AlertTriangle } from "lucide-react"

export default function ClusterPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading cluster...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Server} title="Cluster Management" description="Distributed agent cluster status" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">8</div><div className="text-sm text-slate-400">Active Nodes</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">24</div><div className="text-sm text-slate-400">Running Agents</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">98.5%</div><div className="text-sm text-slate-400">Uptime</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">Healthy</div><div className="text-sm text-slate-400">Cluster Status</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Active Nodes</h3>
          <div className="space-y-2">
            {["Node 1 (us-east)", "Node 2 (us-west)", "Node 3 (eu-west)", "Node 4 (ap-south)"].map((node, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Check className="h-4 w-4 text-emerald-400" />
                <span className="text-white text-sm flex-1">{node}</span>
                <span className="text-xs text-slate-400">Load: {30 + i * 10}%</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
