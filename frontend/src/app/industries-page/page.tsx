"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Building, ArrowRight } from "lucide-react"

export default function IndustriesPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const industries = [
    { name: "Healthcare", icon: "🏥", features: ["HIPAA", "EHR", "Clinical"], color: "text-emerald-400" },
    { name: "Finance", icon: "💰", features: ["PCI-DSS", "SOX", "Trading"], color: "text-yellow-400" },
    { name: "Manufacturing", icon: "🏭", features: ["IoT", "Quality", "Supply Chain"], color: "text-blue-400" },
    { name: "Retail", icon: "🛍️", features: ["Inventory", "CRM", "E-commerce"], color: "text-purple-400" },
    { name: "Education", icon: "📚", features: ["LMS", "Analytics", "Assessment"], color: "text-cyan-400" },
    { name: "Government", icon: "🏛️", features: ["Citizen Services", "Procurement"], color: "text-slate-400" },
    { name: "Legal", icon: "⚖️", features: ["Case Management", "Document Review"], color: "text-amber-400" },
    { name: "Insurance", icon: "🛡️", features: ["Claims", "Underwriting", "Policy"], color: "text-red-400" },
    { name: "Logistics", icon: "🚚", features: ["Route Optimization", "Fleet"], color: "text-orange-400" },
    { name: "Technology", icon: "💻", features: ["DevOps", "Agile", "Code Review"], color: "text-indigo-400" },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading industries...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Building} title="Industries" description="Domain-specific AI solutions for every sector" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {industries.map((industry, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
              <div className="text-3xl mb-3">{industry.icon}</div>
              <h3 className="text-white font-medium mb-2">{industry.name}</h3>
              <div className="flex flex-wrap gap-1 mb-3">
                {industry.features.map((f, j) => (
                  <span key={j} className="px-2 py-0.5 bg-slate-800 text-slate-400 rounded text-xs">{f}</span>
                ))}
              </div>
              <button className="w-full py-2 bg-purple-500/20 text-purple-400 rounded text-sm hover:bg-purple-500/30 flex items-center justify-center gap-1">
                Explore <ArrowRight className="h-3 w-3" />
              </button>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
