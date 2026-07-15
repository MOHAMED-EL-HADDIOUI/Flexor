"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Beaker, Check, AlertTriangle, BarChart3 } from "lucide-react"

export default function TestingPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading testing...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Beaker} title="Testing Platform" description="AI-powered test generation and analysis" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">85%</div><div className="text-sm text-slate-400">Coverage</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">342</div><div className="text-sm text-slate-400">Tests Generated</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">98%</div><div className="text-sm text-slate-400">Pass Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-amber-400">2</div><div className="text-sm text-slate-400">Flaky Tests</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Test Suites</h3>
          <div className="space-y-2">
            {["Unit Tests (280)", "Integration Tests (42)", "E2E Tests (15)", "Load Tests (5)"].map((suite, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Check className="h-4 w-4 text-emerald-400" />
                <span className="text-white text-sm flex-1">{suite}</span>
                <span className="text-xs text-emerald-400">Passing</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
