"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Layers, Plus, GitBranch, FileCode } from "lucide-react"

export default function SoftwareArchitecturePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading architecture...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Layers} title="Software Architecture" description="Design and document system architecture" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">12</div><div className="text-sm text-slate-400">Designs Created</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">8</div><div className="text-sm text-slate-400">ADRs Recorded</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">4</div><div className="text-sm text-slate-400">Tech Stacks</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Recent Designs</h3>
          <div className="space-y-2">
            {["E-commerce Platform", "API Gateway", "Data Pipeline"].map((design, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Layers className="h-4 w-4 text-purple-400" />
                <span className="text-white text-sm flex-1">{design}</span>
                <button className="text-purple-400 text-xs hover:text-purple-300">View</button>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
