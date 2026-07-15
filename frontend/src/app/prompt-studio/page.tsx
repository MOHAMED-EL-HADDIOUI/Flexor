"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { FileText, Plus, GitBranch, TestTube } from "lucide-react"

export default function PromptStudioPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const prompts = [
    { name: "Coach System Prompt", versions: 3, latest: "v3", status: "production" },
    { name: "Evaluation Prompt", versions: 2, latest: "v2", status: "production" },
    { name: "Weekly Report", versions: 1, latest: "v1", status: "draft" },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading prompt studio...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={FileText} title="Prompt Studio" description="Design, version, and test AI prompts" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Prompt Library</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Prompt
          </button>
        </div>
        <div className="space-y-3">
          {prompts.map((prompt, i) => (
            <GlassCard key={i} className="flex items-center gap-4">
              <FileText className="h-5 w-5 text-purple-400" />
              <div className="flex-1">
                <div className="text-white font-medium">{prompt.name}</div>
                <div className="text-slate-400 text-xs">{prompt.versions} versions • Latest: {prompt.latest}</div>
              </div>
              <span className={`px-2 py-0.5 rounded text-xs ${prompt.status === "production" ? "bg-emerald-500/20 text-emerald-400" : "bg-amber-500/20 text-amber-400"}`}>{prompt.status}</span>
              <button className="p-2 hover:bg-slate-700 rounded"><GitBranch className="h-4 w-4 text-slate-400" /></button>
              <button className="p-2 hover:bg-slate-700 rounded"><TestTube className="h-4 w-4 text-slate-400" /></button>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
