"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Search, FileText, CheckSquare, Calendar, FolderKanban } from "lucide-react"

export default function SearchPage() {
  const router = useRouter()
  const [query, setQuery] = useState("")
  const [results, setResults] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const getIcon = (type: string) => {
    if (type === "document") return <FileText className="h-4 w-4 text-blue-400" />
    if (type === "task") return <CheckSquare className="h-4 w-4 text-emerald-400" />
    if (type === "meeting") return <Calendar className="h-4 w-4 text-purple-400" />
    if (type === "project") return <FolderKanban className="h-4 w-4 text-amber-400" />
    return <Search className="h-4 w-4 text-slate-400" />
  }

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading search...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Search} title="Search" description="Search across everything" />
      <div className="p-6 max-w-4xl mx-auto">
        <div className="mb-6">
          <input type="text" value={query} onChange={(e) => setQuery(e.target.value)} placeholder="Search notes, documents, tasks, projects..." className="w-full px-4 py-3 bg-slate-800/50 border border-slate-700 rounded-lg text-white focus:outline-none focus:border-purple-500 text-lg" />
        </div>
        {results.length > 0 && (
          <div className="space-y-2">
            {results.map((result: any, i: number) => (
              <GlassCard key={i} className="flex items-center gap-3 hover:scale-[1.01] transition-transform cursor-pointer">
                {getIcon(result.type)}
                <div className="flex-1">
                  <div className="text-white text-sm font-medium">{result.title}</div>
                  <div className="text-slate-400 text-xs">{result.type} • Score: {result.score}</div>
                </div>
              </GlassCard>
            ))}
          </div>
        )}
      </div>
    </AppLayout>
  )
}
