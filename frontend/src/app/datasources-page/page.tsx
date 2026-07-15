"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Database, Plus, Check, ExternalLink } from "lucide-react"

export default function DataSourcesPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const sources = [
    { name: "PostgreSQL", type: "database", connected: true },
    { name: "Redis", type: "cache", connected: true },
    { name: "S3 Bucket", type: "storage", connected: false },
    { name: "Snowflake", type: "warehouse", connected: false },
    { name: "MongoDB", type: "database", connected: false },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading data sources...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Database} title="Data Sources" description="Connect and manage data sources" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Connected Sources</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> Add Source
          </button>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {sources.map((src, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform">
              <div className="flex items-center justify-between mb-3">
                <div className="flex items-center gap-2">
                  <Database className="h-5 w-5 text-purple-400" />
                  <h3 className="text-white font-medium">{src.name}</h3>
                </div>
                {src.connected ? <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-xs flex items-center gap-1"><Check className="h-3 w-3" /> Connected</span> : <button className="px-3 py-1 bg-purple-500/20 text-purple-400 rounded text-xs hover:bg-purple-500/30 flex items-center gap-1">Connect <ExternalLink className="h-3 w-3" /></button>}
              </div>
              <div className="text-xs text-slate-400">Type: {src.type}</div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
