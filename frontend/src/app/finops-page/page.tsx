"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { DollarSign, TrendingDown, AlertTriangle, Check } from "lucide-react"

export default function FinopsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={DollarSign} title="FinOps" description="Cloud cost optimization & budget management" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-white">$12,500</div><div className="text-sm text-slate-400">Monthly Cost</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">$1,800</div><div className="text-sm text-slate-400">Potential Savings</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">8</div><div className="text-sm text-slate-400">Oversized Resources</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-amber-400">3</div><div className="text-sm text-slate-400">Idle Resources</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Cost by Service</h3>
          <div className="space-y-2">
            {[{svc:"Compute",cost:"$6,000",pct:48},{svc:"Database",cost:"$3,000",pct:24},{svc:"Storage",cost:"$2,000",pct:16},{svc:"Network",cost:"$1,500",pct:12}].map((s,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <DollarSign className="h-4 w-4 text-purple-400" />
                <span className="text-white text-sm flex-1">{s.svc}</span>
                <span className="text-slate-400 text-sm">{s.cost}</span>
                <span className="text-xs text-white">{s.pct}%</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
