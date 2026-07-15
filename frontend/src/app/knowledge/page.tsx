"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { BookOpen, Plus, Search, Tag } from "lucide-react"

export default function KnowledgePage() {
  const router = useRouter()
  const [notes, setNotes] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading knowledge base...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={BookOpen} title="Knowledge Base" description="Your personal knowledge workspace" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="flex items-center gap-3 mb-6">
          <div className="flex-1 relative">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
            <input type="text" placeholder="Search knowledge..." className="w-full pl-10 pr-4 py-2 bg-slate-800/50 border border-slate-700 rounded-lg text-white text-sm focus:outline-none focus:border-purple-500" />
          </div>
          <button className="px-4 py-2 bg-purple-500 text-white rounded-lg text-sm hover:bg-purple-600 flex items-center gap-2">
            <Plus className="h-4 w-4" /> New Note
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {notes.length === 0 ? (
            <GlassCard className="col-span-full text-center py-12">
              <BookOpen className="h-12 w-12 text-slate-600 mx-auto mb-3" />
              <p className="text-slate-400 text-sm">Your knowledge base is empty. Start capturing insights.</p>
            </GlassCard>
          ) : (
            notes.map((note: any, i: number) => (
              <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
                <h3 className="text-white font-medium mb-2">{note.title}</h3>
                <p className="text-slate-400 text-sm mb-3 line-clamp-2">{note.content}</p>
                <div className="flex items-center gap-2">
                  {note.tags?.map((tag: string, j: number) => (
                    <span key={j} className="px-2 py-0.5 bg-purple-500/20 text-purple-400 rounded text-xs flex items-center gap-1">
                      <Tag className="h-2 w-2" /> {tag}
                    </span>
                  ))}
                </div>
              </GlassCard>
            ))
          )}
        </div>
      </div>
    </AppLayout>
  )
}
