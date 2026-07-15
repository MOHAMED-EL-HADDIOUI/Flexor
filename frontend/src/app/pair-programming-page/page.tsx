"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Users, Lightbulb, Code, AlertTriangle } from "lucide-react"

export default function PairProgrammingPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading pair programming...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Users} title="AI Pair Programming" description="Real-time AI coding assistance" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">156</div><div className="text-sm text-slate-400">Sessions Today</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">89%</div><div className="text-sm text-slate-400">Acceptance Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">2.3s</div><div className="text-sm text-slate-400">Avg Response Time</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Recent Suggestions</h3>
          <div className="space-y-2">
            {[
              { type: "refactor", suggestion: "Extract method for better readability", confidence: "92%" },
              { type: "security", suggestion: "Add input validation", confidence: "88%" },
              { type: "performance", suggestion: "Cache expensive computation", confidence: "85%" },
            ].map((item, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Lightbulb className="h-4 w-4 text-purple-400" />
                <div className="flex-1">
                  <div className="text-white text-sm">{item.suggestion}</div>
                  <div className="text-slate-400 text-xs">Type: {item.type} • {item.confidence} confidence</div>
                </div>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
