"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { DollarSign, TrendingUp, Target, BarChart3 } from "lucide-react"

export default function RevenuePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={DollarSign} title="Revenue Intelligence" description="Sales forecasting, pipeline, opportunity scoring" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">$18.6M</div><div className="text-sm text-slate-400">ARR</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">$12.5M</div><div className="text-sm text-slate-400">Pipeline</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">28%</div><div className="text-sm text-slate-400">Win Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">45 days</div><div className="text-sm text-slate-400">Avg Sales Cycle</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Pipeline by Stage</h3>
          <div className="space-y-2">
            {[{stage:"Discovery",value:"$3M",deals:15},{stage:"Proposal",value:"$4.5M",deals:12},{stage:"Negotiation",value:"$3.5M",deals:8},{stage:"Closing",value:"$1.5M",deals:3}].map((s,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Target className="h-4 w-4 text-purple-400" />
                <span className="text-white text-sm flex-1">{s.stage}</span>
                <span className="text-slate-400 text-sm">{s.deals} deals</span>
                <span className="text-white text-sm">{s.value}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
