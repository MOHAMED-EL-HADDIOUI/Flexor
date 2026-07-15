"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { GitBranch, Check, ArrowRight, RotateCcw } from "lucide-react"

export default function GitopsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={GitBranch} title="GitOps" description="ArgoCD/FluxCD progressive delivery" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">12</div><div className="text-sm text-slate-400">Active Deployments</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">Synced</div><div className="text-sm text-slate-400">Git State</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">3</div><div className="text-sm text-slate-400">Environments</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">98%</div><div className="text-sm text-slate-400">Success Rate</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Recent Syncs</h3>
          <div className="space-y-2">
            {[{app:"api-gateway",env:"prod",status:"synced"},{app:"user-service",env:"staging",status:"synced"},{app:"data-pipeline",env:"dev",status:"syncing"}].map((d,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Check className="h-4 w-4 text-emerald-400" />
                <div className="flex-1"><div className="text-white text-sm">{d.app}</div><div className="text-slate-400 text-xs">→ {d.env}</div></div>
                <span className={`text-xs ${d.status==="synced"?"text-emerald-400":"text-amber-400"}`}>{d.status}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
