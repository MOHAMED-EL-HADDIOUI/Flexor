"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Settings, Check, AlertTriangle, Play } from "lucide-react"

export default function DevOpsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading DevOps...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Settings} title="DevOps Center" description="CI/CD pipelines and deployment management" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">12</div><div className="text-sm text-slate-400">Active Pipelines</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">98%</div><div className="text-sm text-slate-400">Success Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">5 min</div><div className="text-sm text-slate-400">Avg Deploy Time</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Recent Deployments</h3>
          <div className="space-y-2">
            {[
              { name: "v2.1.0 Production", status: "success", time: "2 hours ago" },
              { name: "v2.1.0 Staging", status: "success", time: "4 hours ago" },
              { name: "v2.0.1 Hotfix", status: "success", time: "1 day ago" },
            ].map((deploy, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Check className="h-4 w-4 text-emerald-400" />
                <div className="flex-1">
                  <div className="text-white text-sm">{deploy.name}</div>
                  <div className="text-slate-400 text-xs">{deploy.time}</div>
                </div>
                <span className="text-xs text-emerald-400">{deploy.status}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
