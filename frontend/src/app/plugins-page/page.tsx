"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Puzzle, Plus, Download, Star } from "lucide-react"

export default function PluginsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const plugins = [
    { name: "Advanced Analytics", version: "2.1.0", author: "Flexor Labs", rating: 4.8, installed: true },
    { name: "Custom Dashboards", version: "1.5.0", author: "Community", rating: 4.6, installed: true },
    { name: "Export Suite", version: "1.2.0", author: "Flexor Labs", rating: 4.7, installed: false },
    { name: "Voice Commands", version: "1.0.0", author: "Community", rating: 4.3, installed: false },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading plugins...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Puzzle} title="Plugins" description="Extend Flexor with plugins" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Installed Plugins</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> Browse Plugins
          </button>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {plugins.map((plugin, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform">
              <div className="flex items-center justify-between mb-3">
                <div className="flex items-center gap-2">
                  <Puzzle className="h-5 w-5 text-purple-400" />
                  <h3 className="text-white font-medium">{plugin.name}</h3>
                </div>
                <div className="flex items-center gap-1 text-yellow-400 text-sm"><Star className="h-3 w-3 fill-current" /> {plugin.rating}</div>
              </div>
              <div className="text-xs text-slate-400 mb-3">v{plugin.version} by {plugin.author}</div>
              <button className={`w-full py-2 rounded-lg text-sm font-medium transition-colors ${plugin.installed ? "bg-emerald-500/20 text-emerald-400" : "bg-purple-500 text-white hover:bg-purple-600"}`}>
                {plugin.installed ? "Installed" : "Install"}
              </button>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
