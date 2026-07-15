"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Calendar, Plus, Clock, Users } from "lucide-react"

export default function CalendarPage() {
  const router = useRouter()
  const [events, setEvents] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading calendar...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Calendar} title="Calendar" description="Schedule meetings and focus sessions" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Today&apos;s Schedule</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Event
          </button>
        </div>
        <div className="space-y-3">
          {events.length === 0 ? (
            <GlassCard className="text-center py-8">
              <Calendar className="h-12 w-12 text-slate-600 mx-auto mb-3" />
              <p className="text-slate-400 text-sm">No events today. Schedule a meeting or focus session.</p>
            </GlassCard>
          ) : (
            events.map((event: any, i: number) => (
              <GlassCard key={i} className="flex items-center gap-4">
                <div className="w-1 h-12 bg-purple-500 rounded-full" />
                <div className="flex-1">
                  <div className="text-white font-medium">{event.title}</div>
                  <div className="text-slate-400 text-sm flex items-center gap-2">
                    <Clock className="h-3 w-3" /> {event.start} - {event.end}
                    {event.type === "meeting" && <><Users className="h-3 w-3 ml-2" /> Meeting</>}
                  </div>
                </div>
              </GlassCard>
            ))
          )}
        </div>
      </div>
    </AppLayout>
  )
}
