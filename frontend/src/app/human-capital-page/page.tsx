"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Users, BookOpen, AlertTriangle, TrendingUp } from "lucide-react"

export default function HumanCapitalPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Users} title="Human Capital Intelligence" description="Talent, hiring, workforce planning, performance" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">138</div><div className="text-sm text-slate-400">Headcount</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">12</div><div className="text-sm text-slate-400">Open Positions</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">8%</div><div className="text-sm text-slate-400">Attrition Rate</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">3.8</div><div className="text-sm text-slate-400">Avg Rating</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Skills Gaps</h3>
          <div className="space-y-2">
            {[{skill:"Cloud Architecture",severity:"high"},{skill:"ML Engineering",severity:"high"},{skill:"Product Management",severity:"medium"}].map((s,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <AlertTriangle className="h-4 w-4 text-amber-400" />
                <span className="text-white text-sm flex-1">{s.skill}</span>
                <span className={`text-xs ${s.severity==="high"?"text-red-400":"text-amber-400"}`}>{s.severity}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
