"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Repeat, CheckCircle, Flame } from "lucide-react"

export default function HabitsPage() {
  const router = useRouter()
  const [habits, setHabits] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading habits...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Repeat} title="Habits" description="Track your daily cognitive habits" />
      <div className="p-6 max-w-4xl mx-auto">
        <GlassCard className="mb-6">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-white">Daily Habits</h3>
            <button className="px-3 py-1.5 bg-purple-500/20 text-purple-400 rounded-lg text-sm hover:bg-purple-500/30">+ Add Habit</button>
          </div>
          {habits.length === 0 ? (
            <div className="text-center py-8">
              <Repeat className="h-12 w-12 text-slate-600 mx-auto mb-3" />
              <p className="text-slate-400 text-sm">No habits tracked yet. Start building positive habits.</p>
            </div>
          ) : (
            <div className="space-y-3">
              {habits.map((habit: any, i: number) => (
                <div key={i} className="flex items-center gap-3 p-3 bg-slate-800/50 rounded-lg">
                  {habit.completed ? <CheckCircle className="h-5 w-5 text-emerald-400" /> : <div className="h-5 w-5 rounded-full border-2 border-slate-500" />}
                  <div className="flex-1">
                    <div className="text-white text-sm font-medium">{habit.name}</div>
                    <div className="text-slate-400 text-xs">{habit.frequency}</div>
                  </div>
                  <div className="flex items-center gap-1 text-orange-400 text-sm">
                    <Flame className="h-4 w-4" /> {habit.streak}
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
