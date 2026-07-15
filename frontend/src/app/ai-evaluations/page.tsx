"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { BarChart3, Plus, Check, AlertTriangle } from "lucide-react"

export default function AIEvaluationsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading AI evaluations...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={BarChart3} title="AI Evaluations" description="Benchmark and evaluate AI models" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">94%</div><div className="text-sm text-slate-400">Accuracy</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">91%</div><div className="text-sm text-slate-400">Faithfulness</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">88%</div><div className="text-sm text-slate-400">Relevance</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-amber-400">2%</div><div className="text-sm text-slate-400">Hallucination</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Recent Evaluations</h3>
          <div className="space-y-2">
            {["GPT-4o Mini vs Claude 3 Haiku", "Weekly Report Prompt v2 vs v1", "Evaluation Prompt Optimization"].map((eval_, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <BarChart3 className="h-4 w-4 text-purple-400" />
                <span className="text-white text-sm flex-1">{eval_}</span>
                <span className="text-xs text-emerald-400">Completed</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
