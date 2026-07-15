"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { DollarSign, TrendingUp, AlertTriangle, Check } from "lucide-react"

export default function CostCenterPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading cost center...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={DollarSign} title="Cost Center" description="AI cost management and optimization" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-white">$245</div><div className="text-sm text-slate-400">This Month</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">$8.20</div><div className="text-sm text-slate-400">Daily Average</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">$0.054</div><div className="text-sm text-slate-400">Per 1K Tokens</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">On Track</div><div className="text-sm text-slate-400">Budget Status</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Provider Costs</h3>
          <div className="space-y-2">
            {[
              { name: "OpenAI", cost: "$120", tokens: "2.1M", trend: "+15%" },
              { name: "Anthropic", cost: "$85", tokens: "1.2M", trend: "+8%" },
              { name: "Ollama", cost: "$0", tokens: "800K", trend: "stable" },
              { name: "Gemini", cost: "$40", tokens: "420K", trend: "+22%" },
            ].map((provider, i) => (
              <div key={i} className="flex items-center gap-4 p-2 bg-slate-800/50 rounded">
                <span className="text-white text-sm flex-1">{provider.name}</span>
                <span className="text-slate-400 text-sm">{provider.tokens} tokens</span>
                <span className="text-white text-sm font-medium">{provider.cost}</span>
                <span className={`text-xs ${provider.trend.startsWith("+") ? "text-amber-400" : "text-slate-400"}`}>{provider.trend}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
