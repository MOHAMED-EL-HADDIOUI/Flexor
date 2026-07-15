"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Box, Plus, Check, AlertTriangle } from "lucide-react"

export default function ModelRegistryPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const models = [
    { name: "GPT-4o Mini", provider: "OpenAI", status: "production", latency: "1.2s", cost: "$0.15/1K" },
    { name: "Claude 3 Haiku", provider: "Anthropic", status: "staging", latency: "1.5s", cost: "$0.25/1K" },
    { name: "Gemini Flash", provider: "Google", status: "production", latency: "0.9s", cost: "$0.075/1K" },
    { name: "Llama 3 8B", provider: "Ollama", status: "production", latency: "3.2s", cost: "Free" },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading model registry...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Box} title="Model Registry" description="Manage AI models and providers" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Registered Models</h3>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> Register Model
          </button>
        </div>
        <div className="space-y-3">
          {models.map((model, i) => (
            <GlassCard key={i} className="flex items-center gap-4">
              <Box className="h-5 w-5 text-purple-400" />
              <div className="flex-1">
                <div className="text-white font-medium">{model.name}</div>
                <div className="text-slate-400 text-xs">{model.provider} • {model.latency} • {model.cost}</div>
              </div>
              <span className={`px-2 py-0.5 rounded text-xs ${model.status === "production" ? "bg-emerald-500/20 text-emerald-400" : "bg-amber-500/20 text-amber-400"}`}>{model.status}</span>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
