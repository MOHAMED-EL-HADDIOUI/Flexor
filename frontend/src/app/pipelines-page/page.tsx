"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { GitBranch, Plus, Play, CheckCircle, AlertTriangle } from "lucide-react"

export default function PipelinesPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading pipelines...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={GitBranch} title="Data Pipelines" description="ETL/ELT pipeline management" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Active Pipelines</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Pipeline
          </button>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {[
            { name: "CRM Sync", status: "running", lastRun: "5 min ago", records: 1250 },
            { name: "Analytics Import", status: "completed", lastRun: "1 hour ago", records: 8900 },
            { name: "Vector Indexing", status: "running", lastRun: "10 min ago", records: 450 },
          ].map((pipe, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform">
              <div className="flex items-center justify-between mb-3">
                <h3 className="text-white font-medium">{pipe.name}</h3>
                {pipe.status === "running" ? <span className="px-2 py-0.5 bg-blue-500/20 text-blue-400 rounded text-xs flex items-center gap-1"><Play className="h-3 w-3" /> Running</span> : <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-xs flex items-center gap-1"><CheckCircle className="h-3 w-3" /> Done</span>}
              </div>
              <div className="text-xs text-slate-400">Last: {pipe.lastRun} • {pipe.records.toLocaleString()} records</div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
