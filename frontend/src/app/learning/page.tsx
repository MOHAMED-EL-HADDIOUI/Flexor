"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { BookOpen, ArrowRight, Clock } from "lucide-react"

export default function LearningPage() {
  const router = useRouter()
  const [paths, setPaths] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    const loadPaths = async () => {
      try {
        const data = await api.intelligence.getLearningPaths()
        setPaths(data)
      } catch (err) { console.error(err) }
      finally { setLoading(false) }
    }
    loadPaths()
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading learning paths...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={BookOpen} title="Learning Paths" description="Personalized cognitive development programs" />
      <div className="p-6 max-w-4xl mx-auto">
        <GlassCard className="mb-6">
          <h3 className="text-lg font-semibold text-white mb-4">Your Learning Paths</h3>
          {paths.length === 0 ? (
            <div className="text-center py-8">
              <BookOpen className="h-12 w-12 text-slate-600 mx-auto mb-3" />
              <p className="text-slate-400 text-sm">No learning paths yet. Complete challenges to unlock personalized paths.</p>
            </div>
          ) : (
            <div className="space-y-3">
              {paths.map((path: any, i: number) => (
                <div key={i} className="p-4 bg-slate-800/50 rounded-lg hover:bg-slate-800/70 transition-colors cursor-pointer">
                  <div className="flex items-center justify-between mb-2">
                    <h4 className="text-white font-medium">{path.title}</h4>
                    <ArrowRight className="h-4 w-4 text-slate-400" />
                  </div>
                  <p className="text-slate-400 text-sm mb-3">{path.description}</p>
                  <div className="flex items-center gap-4 text-xs text-slate-500">
                    <span className="flex items-center gap-1"><Clock className="h-3 w-3" /> {path.estimated_completion_days} days</span>
                    <span>{path.progress_percent}% complete</span>
                    <span className="px-2 py-0.5 bg-purple-500/20 text-purple-400 rounded">{path.target_dimension}</span>
                  </div>
                </div>
              ))}
            </div>
          )}
        </GlassCard>
      </div>
    </AppLayout>
  )
}
