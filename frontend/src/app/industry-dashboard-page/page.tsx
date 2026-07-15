"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { BarChart3, TrendingUp, Users, Target } from "lucide-react"

export default function IndustryDashboardPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading industry dashboard...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={BarChart3} title="Industry Dashboard" description="Sector-specific intelligence and analytics" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">10</div><div className="text-sm text-slate-400">Industries</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">60+</div><div className="text-sm text-slate-400">Templates</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">18+</div><div className="text-sm text-slate-400">AI Agents</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">12+</div><div className="text-sm text-slate-400">Compliance Packs</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Industry Performance</h3>
          <div className="space-y-2">
            {["Healthcare", "Finance", "Manufacturing", "Retail", "Education"].map((industry, i) => (
              <div key={i} className="flex items-center gap-3">
                <span className="text-sm text-slate-400 w-28">{industry}</span>
                <div className="flex-1 h-2 bg-slate-800 rounded-full">
                  <div className="h-2 bg-purple-500 rounded-full" style={{ width: `${65 + i * 5}%` }} />
                </div>
                <span className="text-sm text-white">{65 + i * 5}%</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
