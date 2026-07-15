"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { DollarSign, TrendingUp, AlertTriangle, Check } from "lucide-react"

export default function FinanceOperationsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={DollarSign} title="Finance Operations" description="Budget planning, forecasting, profitability" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">72%</div><div className="text-sm text-slate-400">Gross Margin</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">18%</div><div className="text-sm text-slate-400">Operating Margin</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">24 mo</div><div className="text-sm text-slate-400">Runway</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">15x</div><div className="text-sm text-slate-400">LTV/CAC Ratio</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Expense Breakdown</h3>
          <div className="space-y-2">
            {[{cat:"Salaries",pct:67,amount:"$3.6M"},{cat:"Infrastructure",pct:15,amount:"$800K"},{cat:"Marketing",pct:11,amount:"$600K"},{cat:"Operations",pct:7,amount:"$400K"}].map((e,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <DollarSign className="h-4 w-4 text-purple-400" />
                <span className="text-white text-sm flex-1">{e.cat}</span>
                <span className="text-slate-400 text-sm">{e.amount}</span>
                <span className="text-white text-sm">{e.pct}%</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
