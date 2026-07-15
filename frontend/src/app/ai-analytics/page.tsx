"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Brain, Zap, DollarSign, Clock, AlertTriangle } from "lucide-react"

export default function AIAnalyticsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading AI analytics...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Brain} title="AI Analytics" description="Monitor AI usage, costs, and quality" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="flex items-center gap-2 mb-2"><Zap className="h-4 w-4 text-purple-400" /><span className="text-sm text-slate-400">API Calls</span></div><div className="text-2xl font-bold text-white">4,521</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><DollarSign className="h-4 w-4 text-emerald-400" /><span className="text-sm text-slate-400">Cost</span></div><div className="text-2xl font-bold text-white">$245</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><Clock className="h-4 w-4 text-blue-400" /><span className="text-sm text-slate-400">Avg Latency</span></div><div className="text-2xl font-bold text-white">1.2s</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><AlertTriangle className="h-4 w-4 text-amber-400" /><span className="text-sm text-slate-400">Hallucinations</span></div><div className="text-2xl font-bold text-white">2%</div></GlassCard>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-4">Provider Usage</h3>
            <div className="space-y-2">
              {[{ name: "OpenAI", calls: 2100, cost: "$120" }, { name: "Anthropic", calls: 1200, cost: "$85" }, { name: "Ollama", calls: 800, cost: "$0" }, { name: "Gemini", calls: 421, cost: "$40" }].map((p, i) => (
                <div key={i} className="flex justify-between text-sm"><span className="text-slate-400">{p.name}</span><span className="text-white">{p.calls} calls • {p.cost}</span></div>
              ))}
            </div>
          </GlassCard>

          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-4">Quality Metrics</h3>
            <div className="space-y-2">
              {[{ name: "Accuracy", value: "94%" }, { name: "Faithfulness", value: "91%" }, { name: "Relevance", value: "88%" }, { name: "Cache Hit Rate", value: "72%" }].map((m, i) => (
                <div key={i} className="flex justify-between text-sm"><span className="text-slate-400">{m.name}</span><span className="text-white">{m.value}</span></div>
              ))}
            </div>
          </GlassCard>
        </div>
      </div>
    </AppLayout>
  )
}
