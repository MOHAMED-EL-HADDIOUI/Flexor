"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { GitBranch, Play } from "lucide-react"

export default function DigitalTwinsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const twins = [
    { name: "Hospital Twin", industry: "Healthcare", kpis: 4, status: "ready" },
    { name: "Factory Twin", industry: "Manufacturing", kpis: 4, status: "ready" },
    { name: "Retail Twin", industry: "Retail", kpis: 4, status: "ready" },
    { name: "University Twin", industry: "Education", kpis: 4, status: "ready" },
    { name: "Bank Twin", industry: "Finance", kpis: 4, status: "ready" },
    { name: "Government Twin", industry: "Government", kpis: 4, status: "ready" },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading digital twins...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={GitBranch} title="Industry Digital Twins" description="Sector-specific organizational simulations" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {twins.map((twin, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
              <div className="flex items-center justify-between mb-3">
                <h3 className="text-white font-medium">{twin.name}</h3>
                <span className="px-2 py-0.5 bg-purple-500/20 text-purple-400 rounded text-xs">{twin.industry}</span>
              </div>
              <div className="text-sm text-slate-400 mb-3">{twin.kpis} KPIs tracked</div>
              <button className="w-full py-2 bg-purple-500/20 text-purple-400 rounded text-sm hover:bg-purple-500/30 flex items-center justify-center gap-1">
                <Play className="h-3 w-3" /> Create Twin
              </button>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
