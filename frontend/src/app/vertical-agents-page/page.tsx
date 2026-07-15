"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Bot, Play, Check } from "lucide-react"

export default function VerticalAgentsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const agents = [
    { name: "Medical Assistant", industry: "Healthcare", capabilities: ["Patient Analysis", "Clinical Support"] },
    { name: "Financial Analyst", industry: "Finance", capabilities: ["Risk Analysis", "Portfolio Optimization"] },
    { name: "Compliance Officer", industry: "General", capabilities: ["Policy Enforcement", "Audit Support"] },
    { name: "Manufacturing Planner", industry: "Manufacturing", capabilities: ["Production Planning", "Quality Control"] },
    { name: "Legal Assistant", industry: "Legal", capabilities: ["Document Review", "Case Analysis"] },
    { name: "Education Coach", industry: "Education", capabilities: ["Curriculum Design", "Student Assessment"] },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading vertical agents...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Bot} title="Vertical AI Agents" description="Industry-specialized AI agents" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {agents.map((agent, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform">
              <div className="flex items-center gap-2 mb-3">
                <Bot className="h-5 w-5 text-purple-400" />
                <h3 className="text-white font-medium">{agent.name}</h3>
              </div>
              <span className="px-2 py-0.5 bg-purple-500/20 text-purple-400 rounded text-xs mb-3 inline-block">{agent.industry}</span>
              <div className="flex flex-wrap gap-1 mb-3">
                {agent.capabilities.map((cap, j) => (
                  <span key={j} className="px-2 py-0.5 bg-slate-800 text-slate-400 rounded text-xs">{cap}</span>
                ))}
              </div>
              <button className="w-full py-2 bg-purple-500/20 text-purple-400 rounded text-sm hover:bg-purple-500/30 flex items-center justify-center gap-1">
                <Play className="h-3 w-3" /> Deploy
              </button>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
