"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Timer, Play, Pause, RotateCcw } from "lucide-react"

export default function FocusPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  const [isRunning, setIsRunning] = useState(false)
  const [timeLeft, setTimeLeft] = useState(25 * 60)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  useEffect(() => {
    let interval: NodeJS.Timeout
    if (isRunning && timeLeft > 0) {
      interval = setInterval(() => setTimeLeft(t => t - 1), 1000)
    }
    return () => clearInterval(interval)
  }, [isRunning, timeLeft])

  const formatTime = (seconds: number) => {
    const m = Math.floor(seconds / 60)
    const s = seconds % 60
    return `${m.toString().padStart(2, "0")}:${s.toString().padStart(2, "0")}`
  }

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading focus...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Timer} title="Focus Session" description="Deep work with the Pomodoro technique" />
      <div className="p-6 max-w-2xl mx-auto">
        <GlassCard className="text-center py-12">
          <div className="text-8xl font-mono text-white mb-8">{formatTime(timeLeft)}</div>
          <div className="flex items-center justify-center gap-4 mb-8">
            <button
              onClick={() => setIsRunning(!isRunning)}
              className="w-16 h-16 rounded-full bg-purple-500 flex items-center justify-center hover:bg-purple-600 transition-colors"
            >
              {isRunning ? <Pause className="h-8 w-8 text-white" /> : <Play className="h-8 w-8 text-white" />}
            </button>
            <button
              onClick={() => { setIsRunning(false); setTimeLeft(25 * 60) }}
              className="w-12 h-12 rounded-full bg-slate-700 flex items-center justify-center hover:bg-slate-600 transition-colors"
            >
              <RotateCcw className="h-5 w-5 text-slate-300" />
            </button>
          </div>
          <div className="flex items-center justify-center gap-4 text-sm text-slate-400">
            <button onClick={() => setTimeLeft(25 * 60)} className="px-3 py-1 rounded bg-slate-800 hover:bg-slate-700">25 min</button>
            <button onClick={() => setTimeLeft(15 * 60)} className="px-3 py-1 rounded bg-slate-800 hover:bg-slate-700">15 min</button>
            <button onClick={() => setTimeLeft(5 * 60)} className="px-3 py-1 rounded bg-slate-800 hover:bg-slate-700">5 min</button>
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
