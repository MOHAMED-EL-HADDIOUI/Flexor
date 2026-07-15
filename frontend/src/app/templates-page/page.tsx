"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { LayoutTemplate, Download, Star, ArrowRight } from "lucide-react"

export default function TemplatesPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const templates = [
    { name: "Employee Onboarding", category: "HR", rating: 4.8, downloads: 1250, description: "Automate new hire onboarding process" },
    { name: "Incident Response", category: "Operations", rating: 4.9, downloads: 890, description: "Standardized incident management workflow" },
    { name: "Sprint Planning", category: "Engineering", rating: 4.7, downloads: 650, description: "Automated sprint planning and task assignment" },
    { name: "Document Review", category: "Content", rating: 4.6, downloads: 520, description: "AI-assisted document review and approval" },
    { name: "Customer Onboarding", category: "Sales", rating: 4.5, downloads: 430, description: "Streamline customer onboarding experience" },
    { name: "Knowledge Publishing", category: "Knowledge", rating: 4.4, downloads: 380, description: "Publish and distribute knowledge base articles" },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading templates...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={LayoutTemplate} title="Template Library" description="Pre-built workflow and automation templates" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {templates.map((tpl, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
              <div className="flex items-center justify-between mb-3">
                <span className="px-2 py-0.5 bg-purple-500/20 text-purple-400 rounded text-xs">{tpl.category}</span>
                <div className="flex items-center gap-1 text-yellow-400 text-sm"><Star className="h-3 w-3 fill-current" /> {tpl.rating}</div>
              </div>
              <h3 className="text-white font-medium mb-2">{tpl.name}</h3>
              <p className="text-slate-400 text-sm mb-3">{tpl.description}</p>
              <div className="flex items-center justify-between">
                <span className="text-slate-500 text-xs">{tpl.downloads} downloads</span>
                <button className="text-purple-400 text-sm flex items-center gap-1 hover:text-purple-300">Use <ArrowRight className="h-3 w-3" /></button>
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
