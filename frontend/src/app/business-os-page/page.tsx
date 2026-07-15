"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Building, Users, DollarSign, Target } from "lucide-react"

export default function BusinessOsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Building} title="Business Operating System" description="Enterprise-wide AI coordination" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">8</div><div className="text-sm text-slate-400">Departments</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">138</div><div className="text-sm text-slate-400">Headcount</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">$8M</div><div className="text-sm text-slate-400">Total Budget</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">24</div><div className="text-sm text-slate-400">Objectives</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Department Overview</h3>
          <div className="space-y-2">
            {[{name:"Engineering",hc:45,budget:"$2.5M"},{name:"Sales",hc:25,budget:"$1.5M"},{name:"Customer Success",hc:18,budget:"$900K"},{name:"Marketing",hc:15,budget:"$1M"},{name:"Finance",hc:12,budget:"$800K"},{name:"Operations",hc:10,budget:"$600K"}].map((d,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Building className="h-4 w-4 text-purple-400" />
                <span className="text-white text-sm flex-1">{d.name}</span>
                <span className="text-slate-400 text-sm">{d.hc} people</span>
                <span className="text-white text-sm">{d.budget}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
