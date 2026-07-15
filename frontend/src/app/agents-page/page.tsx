"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Bot, Plus, Play, Settings } from "lucide-react"

export default function AgentsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const agents = [
    { name: "Research Agent", type: "research", tools: ["search", "web_fetch"], status: "active" },
    { name: "Meeting Assistant", type: "meeting_assistant", tools: ["calendar", "documents"], status: "active" },
    { name: "Documentation Agent", type: "documentation", tools: ["documents", "search"], status: "active" },
    { name: "Project Assistant", type: "project", tools: ["projects", "calendar"], status: "idle" },
    { name: "Analytics Assistant", type: "analytics", tools: ["analytics", "reports"], status: "active" },
    { name: "Coding Assistant", type: "coding", tools: ["github", "search"], status: "idle" },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading agents...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Bot} title="AI Agents" description="Manage your AI agents" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Active Agents</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Agent
          </button>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {agents.map((agent, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform">
              <div className="flex items-center justify-between mb-3">
                <div className="flex items-center gap-2">
                  <Bot className="h-5 w-5 text-purple-400" />
                  <h3 className="text-white font-medium">{agent.name}</h3>
                </div>
                <button className="p-1 hover:bg-slate-700 rounded"><Settings className="h-4 w-4 text-slate-400" /></button>
              </div>
              <div className="flex flex-wrap gap-1 mb-3">
                {agent.tools.map((tool, j) => (
                  <span key={j} className="px-2 py-0.5 bg-slate-800 text-slate-400 rounded text-xs">{tool}</span>
                ))}
              </div>
              <div className="flex items-center justify-between">
                <span className={`px-2 py-0.5 rounded text-xs ${agent.status === "active" ? "bg-emerald-500/20 text-emerald-400" : "bg-slate-700 text-slate-400"}`}>{agent.status}</span>
                <button className="px-3 py-1 bg-purple-500/20 text-purple-400 rounded text-xs hover:bg-purple-500/30 flex items-center gap-1"><Play className="h-3 w-3" /> Run</button>
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
