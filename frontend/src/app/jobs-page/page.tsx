"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Briefcase, Plus, Play, Pause, Check } from "lucide-react"

export default function JobsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading jobs...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Briefcase} title="Jobs" description="Long-running background jobs" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Background Jobs</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Job
          </button>
        </div>
        <div className="space-y-3">
          {[
            { name: "Daily Data Sync", type: "scheduled", status: "completed", progress: 100 },
            { name: "Weekly Report Generation", type: "cron", status: "running", progress: 45 },
            { name: "Monthly Analytics", type: "batch", status: "pending", progress: 0 },
          ].map((job, i) => (
            <GlassCard key={i} className="flex items-center gap-4">
              <Briefcase className="h-5 w-5 text-purple-400" />
              <div className="flex-1">
                <div className="text-white font-medium">{job.name}</div>
                <div className="text-slate-400 text-xs">Type: {job.type}</div>
                <div className="w-full h-1.5 bg-slate-700 rounded-full mt-1">
                  <div className="h-1.5 bg-purple-500 rounded-full" style={{ width: `${job.progress}%` }} />
                </div>
              </div>
              <span className={`px-2 py-0.5 rounded text-xs ${job.status === "completed" ? "bg-emerald-500/20 text-emerald-400" : job.status === "running" ? "bg-blue-500/20 text-blue-400" : "bg-slate-700 text-slate-400"}`}>{job.status}</span>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
