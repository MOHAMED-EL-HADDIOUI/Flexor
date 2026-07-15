"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Webhook, Plus, Check, AlertTriangle } from "lucide-react"

export default function WebhooksPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading webhooks...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Webhook} title="Webhooks" description="Manage webhook subscriptions" />
      <div className="p-6 max-w-4xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Active Webhooks</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Webhook
          </button>
        </div>
        <div className="space-y-3">
          {[
            { url: "https://api.example.com/webhook", events: ["challenge.completed", "achievement.unlocked"], status: "active", lastDelivery: "5 min ago" },
            { url: "https://hooks.slack.com/xxx", events: ["notification.created"], status: "active", lastDelivery: "1 hour ago" },
          ].map((wh, i) => (
            <GlassCard key={i} className="flex items-center gap-4">
              <Webhook className="h-5 w-5 text-purple-400" />
              <div className="flex-1">
                <div className="text-white text-sm font-mono">{wh.url}</div>
                <div className="text-slate-400 text-xs">Events: {wh.events.join(", ")} • Last: {wh.lastDelivery}</div>
              </div>
              <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-xs flex items-center gap-1"><Check className="h-3 w-3" /> {wh.status}</span>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
