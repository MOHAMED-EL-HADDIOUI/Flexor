"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { BarChart3, TrendingUp } from "lucide-react"

export default function BenchmarksPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading benchmarks...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={BarChart3} title="Industry Benchmarks" description="Compare performance across industries" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {["Healthcare", "Finance", "Manufacturing", "Retail", "Education", "Technology"].map((industry, i) => (
            <GlassCard key={i}>
              <h3 className="text-white font-medium mb-3">{industry}</h3>
              <div className="space-y-2 text-sm">
                <div className="flex justify-between"><span className="text-slate-400">Productivity</span><span className="text-white">{65 + i * 3}%</span></div>
                <div className="flex justify-between"><span className="text-slate-400">AI Adoption</span><span className="text-white">{55 + i * 2}%</span></div>
                <div className="flex justify-between"><span className="text-slate-400">Efficiency</span><span className="text-white">{70 + i * 2}%</span></div>
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
