"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Truck, Package, TrendingUp, AlertTriangle } from "lucide-react"

export default function SupplyChainPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Truck} title="Supply Chain Intelligence" description="Procurement, inventory, logistics optimization" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">42</div><div className="text-sm text-slate-400">Suppliers</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">$8.5M</div><div className="text-sm text-slate-400">Total Spend</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">92%</div><div className="text-sm text-slate-400">Reliability</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">$680K</div><div className="text-sm text-slate-400">Savings Opp.</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Supply Chain Health</h3>
          <div className="space-y-2">
            {[{metric:"Supplier Reliability",value:"92%",status:"healthy"},{metric:"Lead Time",value:"14 days",status:"healthy"},{metric:"Inventory Turnover",value:"8.2x",status:"healthy"},{metric:"On-Time Delivery",value:"95%",status:"healthy"}].map((m,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Truck className="h-4 w-4 text-purple-400" />
                <span className="text-white text-sm flex-1">{m.metric}</span>
                <span className="text-slate-400 text-sm">{m.value}</span>
                <span className="text-emerald-400 text-xs">{m.status}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
