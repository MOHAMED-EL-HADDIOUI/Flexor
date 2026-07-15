"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Zap, Plus, Play, Pause, CheckCircle, AlertTriangle } from "lucide-react"

export default function AutomationPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading automations...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Zap} title="Automations" description="Automate repetitive work with AI" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-white">12</div><div className="text-sm text-slate-400">Active Rules</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">847</div><div className="text-sm text-slate-400">Executions Today</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">98.2%</div><div className="text-sm text-slate-400">Success Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-amber-400">2</div><div className="text-sm text-slate-400">Failed</div></GlassCard>
        </div>

        <div className="flex items-center justify-between mb-4">
          <h3 className="text-lg font-semibold text-white">Automation Rules</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Rule
          </button>
        </div>

        <div className="space-y-3">
          {[
            { name: "Daily Standup Email", trigger: "schedule", status: "active", lastRun: "6:00 AM" },
            { name: "Slack Notification on PR", trigger: "webhook", status: "active", lastRun: "10 min ago" },
            { name: "Weekly Report Generation", trigger: "schedule", status: "active", lastRun: "Sunday 9:00 AM" },
            { name: "Jira Sync", trigger: "api", status: "active", lastRun: "5 min ago" },
          ].map((rule, i) => (
            <GlassCard key={i} className="flex items-center gap-4">
              <Zap className="h-5 w-5 text-purple-400" />
              <div className="flex-1">
                <div className="text-white font-medium">{rule.name}</div>
                <div className="text-slate-400 text-xs">Trigger: {rule.trigger} • Last: {rule.lastRun}</div>
              </div>
              <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-xs flex items-center gap-1"><CheckCircle className="h-3 w-3" /> {rule.status}</span>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
