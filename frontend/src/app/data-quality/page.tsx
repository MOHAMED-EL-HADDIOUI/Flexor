"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Shield, Check, AlertTriangle, BarChart3 } from "lucide-react"

export default function DataQualityPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading data quality...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Shield} title="Data Quality" description="Monitor and improve data quality" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">92.5</div><div className="text-sm text-slate-400">Quality Score</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">95.2%</div><div className="text-sm text-slate-400">Completeness</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">0.3%</div><div className="text-sm text-slate-400">Duplicate Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-amber-400">1.2%</div><div className="text-sm text-slate-400">Anomaly Rate</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Quality Checks</h3>
          <div className="space-y-2">
            {["Schema Validation", "Completeness Check", "Duplicate Detection", "Anomaly Detection", "Freshness Monitoring"].map((check, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Check className="h-4 w-4 text-emerald-400" />
                <span className="text-white text-sm">{check}</span>
                <span className="ml-auto text-xs text-emerald-400">Passing</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
