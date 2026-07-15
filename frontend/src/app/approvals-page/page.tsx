"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { CheckCircle, XCircle, Clock } from "lucide-react"

export default function ApprovalsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading approvals...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={CheckCircle} title="Approvals" description="Review and approve pending actions" />
      <div className="p-6 max-w-4xl mx-auto">
        <div className="space-y-3">
          {[
            { question: "Publish Q3 Report to stakeholders?", workflow: "Report Pipeline", options: ["Approve", "Revise", "Reject"] },
            { question: "Deploy new knowledge base update?", workflow: "Knowledge Sync", options: ["Approve", "Delay"] },
            { question: "Share analytics with partner team?", workflow: "Data Sharing", options: ["Approve", "Reject"] },
          ].map((approval, i) => (
            <GlassCard key={i}>
              <div className="flex items-start gap-3 mb-3">
                <Clock className="h-5 w-5 text-amber-400 mt-0.5" />
                <div className="flex-1">
                  <div className="text-white font-medium">{approval.question}</div>
                  <div className="text-slate-400 text-xs">Workflow: {approval.workflow}</div>
                </div>
              </div>
              <div className="flex gap-2">
                {approval.options.map((opt, j) => (
                  <button key={j} className={`px-3 py-1.5 rounded text-sm font-medium transition-colors ${opt === "Approve" ? "bg-emerald-500/20 text-emerald-400 hover:bg-emerald-500/30" : "bg-slate-700 text-slate-400 hover:bg-slate-600"}`}>
                    {opt}
                  </button>
                ))}
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
