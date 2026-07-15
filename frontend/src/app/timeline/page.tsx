"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Clock, Zap, Target, Brain } from "lucide-react"

export default function TimelinePage() {
  const router = useRouter()
  const [timeline, setTimeline] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const getIcon = (type: string) => {
    if (type.includes("challenge")) return <Target className="h-4 w-4 text-purple-400" />
    if (type.includes("ai")) return <Brain className="h-4 w-4 text-blue-400" />
    if (type.includes("session")) return <Zap className="h-4 w-4 text-yellow-400" />
    return <Clock className="h-4 w-4 text-slate-400" />
  }

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading timeline...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Clock} title="Cognitive Timeline" description="Your daily cognitive activity replay" />
      <div className="p-6 max-w-4xl mx-auto">
        <GlassCard className="mb-6">
          <h3 className="text-lg font-semibold text-white mb-4">Today&apos;s Timeline</h3>
          {timeline.length === 0 ? (
            <p className="text-slate-400 text-sm">No activity recorded yet. Complete a challenge to start your timeline.</p>
          ) : (
            <div className="space-y-3">
              {timeline.map((event: any, i: number) => (
                <div key={i} className="flex items-start gap-3 p-3 bg-slate-800/50 rounded-lg">
                  <div className="mt-1">{getIcon(event.type)}</div>
                  <div>
                    <div className="text-white text-sm font-medium">{event.title}</div>
                    <div className="text-slate-400 text-xs">{event.time} — {event.description}</div>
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
