"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { AlertTriangle, TrendingDown, Check, Wrench } from "lucide-react"

export default function TechnicalDebtPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading technical debt...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Wrench} title="Technical Debt" description="Track and manage technical debt" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-amber-400">120h</div><div className="text-sm text-slate-400">Total Debt</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">45</div><div className="text-sm text-slate-400">Code Smells</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">15</div><div className="text-sm text-slate-400">Bugs</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">Decreasing</div><div className="text-sm text-slate-400">Trend</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Debt by Category</h3>
          <div className="space-y-2">
            {[
              { category: "Code Smells", count: 45, hours: 45, priority: "high" },
              { category: "Duplications", count: 55, hours: 55, priority: "medium" },
              { category: "Bugs", count: 15, hours: 15, priority: "high" },
              { category: "Vulnerabilities", count: 5, hours: 5, priority: "critical" },
            ].map((item, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Wrench className="h-4 w-4 text-amber-400" />
                <div className="flex-1">
                  <div className="text-white text-sm">{item.category}</div>
                  <div className="text-slate-400 text-xs">{item.count} issues • {item.hours} hours</div>
                </div>
                <span className={`px-2 py-0.5 rounded text-xs ${item.priority === "critical" ? "bg-red-500/20 text-red-400" : item.priority === "high" ? "bg-amber-500/20 text-amber-400" : "bg-slate-700 text-slate-400"}`}>{item.priority}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
