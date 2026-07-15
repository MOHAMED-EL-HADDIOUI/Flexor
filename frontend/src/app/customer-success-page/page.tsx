"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Users, Heart, AlertTriangle, TrendingUp } from "lucide-react"

export default function CustomerSuccessPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Users} title="Customer Success" description="Health scoring, churn prediction, renewals" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">92%</div><div className="text-sm text-slate-400">Retention Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">88%</div><div className="text-sm text-slate-400">Renewal Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">42</div><div className="text-sm text-slate-400">NPS</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-amber-400">3</div><div className="text-sm text-slate-400">At Risk</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Customer Segments</h3>
          <div className="space-y-2">
            {[{seg:"Champions",count:12,color:"emerald"},{seg:"Promoters",count:28,color:"purple"},{seg:"Passives",count:35,color:"white"},{seg:"Detractors",count:5,color:"red"},{seg:"At Risk",count:8,color:"amber"}].map((s,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Heart className="h-4 w-4 text-purple-400" />
                <span className="text-white text-sm flex-1">{s.seg}</span>
                <span className={`text-${s.color}-400 text-sm`}>{s.count}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
