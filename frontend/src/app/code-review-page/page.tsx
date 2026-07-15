"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { FileCode, Check, AlertTriangle, Shield } from "lucide-react"

export default function CodeReviewPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading code review...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={FileCode} title="Code Review" description="AI-powered code review and analysis" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">92</div><div className="text-sm text-slate-400">Review Score</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">3</div><div className="text-sm text-slate-400">Issues Found</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">0</div><div className="text-sm text-slate-400">Security Issues</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Recent Reviews</h3>
          <div className="space-y-2">
            {["PR #142: Add user authentication", "PR #141: Fix database migration", "PR #140: Implement caching"].map((review, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Check className="h-4 w-4 text-emerald-400" />
                <span className="text-white text-sm flex-1">{review}</span>
                <span className="text-xs text-emerald-400">Approved</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
