"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Lightbulb, FileText, TrendingUp, Target } from "lucide-react"

export default function ExecutiveAiPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Lightbulb} title="Executive AI Copilot" description="Strategic intelligence, board reports, simulations" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">$18.6M</div><div className="text-sm text-slate-400">ARR</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">22%</div><div className="text-sm text-slate-400">YoY Growth</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">$850K</div><div className="text-sm text-slate-400">Burn Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">24 mo</div><div className="text-sm text-slate-400">Runway</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Strategic Recommendations</h3>
          <div className="space-y-2">
            {[{area:"Growth",rec:"Accelerate enterprise sales team",impact:"high"},{area:"Product",rec:"Prioritize AI-native features",impact:"high"},{area:"Operations",rec:"Automate procurement workflows",impact:"medium"}].map((r,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Lightbulb className="h-4 w-4 text-purple-400" />
                <div className="flex-1"><div className="text-white text-sm">{r.rec}</div><div className="text-slate-400 text-xs">{r.area}</div></div>
                <span className={`text-xs ${r.impact==="high"?"text-emerald-400":"text-amber-400"}`}>{r.impact}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
