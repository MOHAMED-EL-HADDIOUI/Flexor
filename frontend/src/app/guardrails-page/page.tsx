"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Shield, Check, AlertTriangle, Ban } from "lucide-react"

export default function GuardrailsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading guardrails...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Shield} title="AI Guardrails" description="Safety, moderation, and policy enforcement" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <GlassCard><div className="flex items-center gap-2 mb-2"><Check className="h-4 w-4 text-emerald-400" /><span className="text-sm text-slate-400">Prompt Validation</span></div><div className="text-lg font-bold text-emerald-400">Active</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><Shield className="h-4 w-4 text-blue-400" /><span className="text-sm text-slate-400">Output Moderation</span></div><div className="text-lg font-bold text-emerald-400">Active</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><Ban className="h-4 w-4 text-red-400" /><span className="text-sm text-slate-400">Jailbreak Detection</span></div><div className="text-lg font-bold text-emerald-400">Active</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Recent Events</h3>
          <div className="space-y-2">
            {[
              { type: "PII Detected", severity: "high", blocked: true },
              { type: "Jailbreak Attempt", severity: "critical", blocked: true },
              { type: "Output Moderation", severity: "warning", blocked: false },
            ].map((event, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                {event.blocked ? <Ban className="h-4 w-4 text-red-400" /> : <AlertTriangle className="h-4 w-4 text-amber-400" />}
                <span className="text-white text-sm flex-1">{event.type}</span>
                <span className={`text-xs ${event.severity === "critical" ? "text-red-400" : "text-amber-400"}`}>{event.severity}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
