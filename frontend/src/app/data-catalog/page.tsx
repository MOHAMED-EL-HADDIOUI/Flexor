"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { BookOpen, Search, Tag, Users } from "lucide-react"

export default function DataCatalogPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading data catalog...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={BookOpen} title="Data Catalog" description="Discover and manage datasets" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="mb-6 relative">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
          <input type="text" placeholder="Search datasets, glossary terms..." className="w-full pl-10 pr-4 py-2 bg-slate-800/50 border border-slate-700 rounded-lg text-white text-sm focus:outline-none focus:border-purple-500" />
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {[
            { name: "User Activity Logs", owner: "Data Team", tags: ["analytics", "user"], classification: "internal" },
            { name: "Challenge Results", owner: "Product", tags: ["challenges", "scores"], classification: "internal" },
            { name: "AI Usage Metrics", owner: "Engineering", tags: ["ai", "costs"], classification: "confidential" },
          ].map((ds, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
              <h3 className="text-white font-medium mb-2">{ds.name}</h3>
              <div className="flex items-center gap-2 text-xs text-slate-400 mb-3">
                <Users className="h-3 w-3" /> {ds.owner}
                <span className="px-2 py-0.5 bg-slate-800 rounded">{ds.classification}</span>
              </div>
              <div className="flex flex-wrap gap-1">
                {ds.tags.map((tag, j) => (
                  <span key={j} className="px-2 py-0.5 bg-purple-500/20 text-purple-400 rounded text-xs flex items-center gap-1">
                    <Tag className="h-2 w-2" /> {tag}
                  </span>
                ))}
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
