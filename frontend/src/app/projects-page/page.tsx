"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { FolderKanban, Plus, CheckCircle, Clock, AlertCircle } from "lucide-react"

export default function ProjectsPage() {
  const router = useRouter()
  const [projects, setProjects] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading projects...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={FolderKanban} title="Projects" description="Manage your team projects" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Active Projects</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Project
          </button>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {projects.length === 0 ? (
            <GlassCard className="col-span-full text-center py-12">
              <FolderKanban className="h-12 w-12 text-slate-600 mx-auto mb-3" />
              <p className="text-slate-400 text-sm">No projects yet. Create your first project.</p>
            </GlassCard>
          ) : (
            projects.map((proj: any, i: number) => (
              <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
                <h3 className="text-white font-medium mb-2">{proj.name}</h3>
                <div className="flex items-center gap-4 text-xs text-slate-400 mb-3">
                  <span className="flex items-center gap-1"><CheckCircle className="h-3 w-3 text-emerald-400" /> {proj.done || 0} done</span>
                  <span className="flex items-center gap-1"><Clock className="h-3 w-3 text-blue-400" /> {proj.in_progress || 0} in progress</span>
                  <span className="flex items-center gap-1"><AlertCircle className="h-3 w-3 text-slate-400" /> {proj.todo || 0} to do</span>
                </div>
              </GlassCard>
            ))
          )}
        </div>
      </div>
    </AppLayout>
  )
}
