"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Target, Plus, CheckCircle, Circle } from "lucide-react"

export default function GoalsPage() {
  const router = useRouter()
  const [goals, setGoals] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading goals...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Target} title="Goals" description="Track your cognitive improvement goals" />
      <div className="p-6 max-w-4xl mx-auto">
        <GlassCard className="mb-6">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-white">Active Goals</h3>
            <button className="px-3 py-1.5 bg-purple-500/20 text-purple-400 rounded-lg text-sm hover:bg-purple-500/30 flex items-center gap-1">
              <Plus className="h-4 w-4" /> Add Goal
            </button>
          </div>
          {goals.length === 0 ? (
            <div className="text-center py-8">
              <Target className="h-12 w-12 text-slate-600 mx-auto mb-3" />
              <p className="text-slate-400 text-sm">No goals yet. Set your first cognitive improvement goal.</p>
            </div>
          ) : (
            <div className="space-y-3">
              {goals.map((goal: any, i: number) => (
                <div key={i} className="flex items-center gap-3 p-3 bg-slate-800/50 rounded-lg">
                  {goal.completed ? <CheckCircle className="h-5 w-5 text-emerald-400" /> : <Circle className="h-5 w-5 text-slate-500" />}
                  <div className="flex-1">
                    <div className="text-white text-sm font-medium">{goal.title}</div>
                    <div className="text-slate-400 text-xs">{goal.description}</div>
                  </div>
                  <div className="text-right">
                    <div className="text-white text-sm">{goal.progress}%</div>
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
