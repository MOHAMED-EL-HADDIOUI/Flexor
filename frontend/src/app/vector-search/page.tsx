"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Layers, Search, Plus } from "lucide-react"

export default function VectorSearchPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  const [query, setQuery] = useState("")

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading vector search...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Layers} title="Vector Search" description="Semantic search across documents" />
      <div className="p-6 max-w-4xl mx-auto">
        <div className="mb-6 flex gap-3">
          <input type="text" value={query} onChange={(e) => setQuery(e.target.value)} placeholder="Search semantically..." className="flex-1 px-4 py-2 bg-slate-800/50 border border-slate-700 rounded-lg text-white text-sm focus:outline-none focus:border-purple-500" />
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2"><Search className="h-4 w-4" /> Search</button>
          <button className="px-4 py-2 bg-slate-700 text-white rounded-lg text-sm hover:bg-slate-600 flex items-center gap-2"><Plus className="h-4 w-4" /> Index</button>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Index Statistics</h3>
          <div className="grid grid-cols-3 gap-4 text-center">
            <div><div className="text-2xl font-bold text-white">1,247</div><div className="text-sm text-slate-400">Documents</div></div>
            <div><div className="text-2xl font-bold text-white">4,892</div><div className="text-sm text-slate-400">Chunks</div></div>
            <div><div className="text-2xl font-bold text-white">384</div><div className="text-sm text-slate-400">Dimensions</div></div>
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
