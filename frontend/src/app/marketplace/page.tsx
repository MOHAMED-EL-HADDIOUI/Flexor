"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Store, Star, Download, ArrowRight } from "lucide-react"

export default function MarketplacePage() {
  const router = useRouter()
  const [items, setItems] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const mockItems = [
    { id: 1, name: "Advanced Reasoning Agent", type: "agent", rating: 4.8, downloads: 1250, description: "Deep reasoning capabilities for complex problem solving" },
    { id: 2, name: "Writing Enhancement Skill", type: "skill", rating: 4.6, downloads: 890, description: "Improve writing clarity and structure" },
    { id: 3, name: "Code Review Model", type: "model", rating: 4.9, downloads: 2100, description: "AI-powered code review and suggestions" },
    { id: 4, name: "Data Analysis Pipeline", type: "workflow", rating: 4.5, downloads: 650, description: "Automated data analysis and visualization" },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading marketplace...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Store} title="AI Marketplace" description="Discover and deploy AI capabilities" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {mockItems.map((item) => (
            <GlassCard key={item.id} className="hover:scale-[1.02] transition-transform cursor-pointer">
              <div className="flex items-start justify-between mb-3">
                <span className="px-2 py-0.5 bg-purple-500/20 text-purple-400 rounded text-xs">{item.type}</span>
                <div className="flex items-center gap-1 text-yellow-400 text-sm">
                  <Star className="h-3 w-3 fill-current" /> {item.rating}
                </div>
              </div>
              <h3 className="text-white font-semibold mb-2">{item.name}</h3>
              <p className="text-slate-400 text-sm mb-3">{item.description}</p>
              <div className="flex items-center justify-between">
                <span className="text-slate-500 text-xs flex items-center gap-1"><Download className="h-3 w-3" /> {item.downloads}</span>
                <button className="text-purple-400 text-sm flex items-center gap-1 hover:text-purple-300">Install <ArrowRight className="h-3 w-3" /></button>
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
