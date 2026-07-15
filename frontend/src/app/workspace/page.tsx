"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Users, Plus, MessageSquare, Lock } from "lucide-react"

export default function WorkspacePage() {
  const router = useRouter()
  const [workspaces, setWorkspaces] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading workspaces...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Users} title="Workspaces" description="Collaborative workspaces for teams" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Your Workspaces</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Workspace
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {workspaces.length === 0 ? (
            <GlassCard className="col-span-full text-center py-12">
              <Users className="h-12 w-12 text-slate-600 mx-auto mb-3" />
              <p className="text-slate-400 text-sm">No workspaces yet. Create one to collaborate with your team.</p>
            </GlassCard>
          ) : (
            workspaces.map((ws: any, i: number) => (
              <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
                <div className="flex items-center justify-between mb-3">
                  <h3 className="text-white font-medium">{ws.name}</h3>
                  {ws.isPrivate ? <Lock className="h-4 w-4 text-slate-400" /> : <Users className="h-4 w-4 text-slate-400" />}
                </div>
                <p className="text-slate-400 text-sm mb-3">{ws.members} members</p>
                <div className="flex items-center gap-2 text-xs text-slate-500">
                  <MessageSquare className="h-3 w-3" /> {ws.comments || 0} comments
                </div>
              </GlassCard>
            ))
          )}
        </div>
      </div>
    </AppLayout>
  )
}
