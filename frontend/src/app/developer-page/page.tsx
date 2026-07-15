"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Code, Key, BookOpen, Webhook, BarChart3 } from "lucide-react"

export default function DeveloperPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading developer portal...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Code} title="Developer Portal" description="APIs, SDKs, and developer tools" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-6">
          <GlassCard className="hover:scale-[1.02] transition-transform cursor-pointer">
            <Key className="h-8 w-8 text-purple-400 mb-3" />
            <h3 className="text-white font-medium mb-2">API Keys</h3>
            <p className="text-slate-400 text-sm">Manage API authentication</p>
          </GlassCard>
          <GlassCard className="hover:scale-[1.02] transition-transform cursor-pointer">
            <BookOpen className="h-8 w-8 text-blue-400 mb-3" />
            <h3 className="text-white font-medium mb-2">API Explorer</h3>
            <p className="text-slate-400 text-sm">Test API endpoints</p>
          </GlassCard>
          <GlassCard className="hover:scale-[1.02] transition-transform cursor-pointer">
            <Webhook className="h-8 w-8 text-emerald-400 mb-3" />
            <h3 className="text-white font-medium mb-2">Webhooks</h3>
            <p className="text-slate-400 text-sm">Configure webhook integrations</p>
          </GlassCard>
          <GlassCard className="hover:scale-[1.02] transition-transform cursor-pointer">
            <Code className="h-8 w-8 text-amber-400 mb-3" />
            <h3 className="text-white font-medium mb-2">SDKs</h3>
            <p className="text-slate-400 text-sm">Python & TypeScript SDKs</p>
          </GlassCard>
          <GlassCard className="hover:scale-[1.02] transition-transform cursor-pointer">
            <BarChart3 className="h-8 w-8 text-cyan-400 mb-3" />
            <h3 className="text-white font-medium mb-2">API Analytics</h3>
            <p className="text-slate-400 text-sm">Usage and performance metrics</p>
          </GlassCard>
        </div>
      </div>
    </AppLayout>
  )
}
