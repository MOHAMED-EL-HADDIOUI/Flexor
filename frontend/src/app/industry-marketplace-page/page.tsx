"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Store, Star, Download, ArrowRight } from "lucide-react"

export default function IndustryMarketplacePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const solutions = [
    { name: "Healthcare AI Starter", industry: "Healthcare", templates: 3, agents: 2, rating: 4.8 },
    { name: "Finance AI Starter", industry: "Finance", templates: 3, agents: 2, rating: 4.7 },
    { name: "Manufacturing AI Starter", industry: "Manufacturing", templates: 3, agents: 2, rating: 4.6 },
    { name: "Retail AI Starter", industry: "Retail", templates: 3, agents: 2, rating: 4.5 },
    { name: "Education AI Starter", industry: "Education", templates: 3, agents: 2, rating: 4.4 },
    { name: "Legal AI Starter", industry: "Legal", templates: 3, agents: 2, rating: 4.3 },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading industry marketplace...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Store} title="Industry Marketplace" description="Pre-built solutions for every sector" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {solutions.map((sol, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
              <div className="flex items-center justify-between mb-3">
                <span className="px-2 py-0.5 bg-purple-500/20 text-purple-400 rounded text-xs">{sol.industry}</span>
                <div className="flex items-center gap-1 text-yellow-400 text-sm"><Star className="h-3 w-3 fill-current" /> {sol.rating}</div>
              </div>
              <h3 className="text-white font-medium mb-2">{sol.name}</h3>
              <div className="flex items-center gap-4 text-xs text-slate-400 mb-3">
                <span>{sol.templates} templates</span>
                <span>{sol.agents} agents</span>
              </div>
              <button className="w-full py-2 bg-purple-500 text-white rounded text-sm hover:bg-purple-600 flex items-center justify-center gap-1">
                Install <ArrowRight className="h-3 w-3" />
              </button>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
