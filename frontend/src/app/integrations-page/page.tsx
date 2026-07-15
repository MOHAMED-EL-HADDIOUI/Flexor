"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Plug, Check, ExternalLink } from "lucide-react"

export default function IntegrationsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const integrations = [
    { name: "Google Workspace", type: "google_workspace", features: ["Calendar", "Drive", "Gmail"], connected: false },
    { name: "Microsoft 365", type: "microsoft_365", features: ["Outlook", "OneDrive", "Teams"], connected: false },
    { name: "Slack", type: "slack", features: ["Messages", "Channels"], connected: false },
    { name: "GitHub", type: "github", features: ["Repositories", "Issues", "PRs"], connected: false },
    { name: "Jira", type: "jira", features: ["Issues", "Sprints", "Boards"], connected: false },
    { name: "Linear", type: "linear", features: ["Issues", "Projects", "Cycles"], connected: false },
    { name: "Notion", type: "notion", features: ["Pages", "Databases"], connected: false },
    { name: "Trello", type: "trello", features: ["Boards", "Cards", "Lists"], connected: false },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading integrations...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Plug} title="Integrations" description="Connect your favorite tools" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {integrations.map((integration, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform">
              <div className="flex items-center justify-between mb-3">
                <h3 className="text-white font-medium">{integration.name}</h3>
                {integration.connected ? (
                  <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-xs flex items-center gap-1"><Check className="h-3 w-3" /> Connected</span>
                ) : (
                  <button className="px-3 py-1 bg-purple-500/20 text-purple-400 rounded text-xs hover:bg-purple-500/30 flex items-center gap-1">Connect <ExternalLink className="h-3 w-3" /></button>
                )}
              </div>
              <div className="flex flex-wrap gap-1">
                {integration.features.map((f, j) => (
                  <span key={j} className="px-2 py-0.5 bg-slate-800 text-slate-400 rounded text-xs">{f}</span>
                ))}
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
