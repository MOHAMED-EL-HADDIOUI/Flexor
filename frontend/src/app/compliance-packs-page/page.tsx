"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Shield, Check, AlertTriangle } from "lucide-react"

export default function CompliancePacksPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const packs = [
    { name: "HIPAA", industry: "Healthcare", controls: 45, status: "available" },
    { name: "GDPR", industry: "General", controls: 35, status: "available" },
    { name: "PCI-DSS", industry: "Finance", controls: 40, status: "available" },
    { name: "ISO 27001", industry: "General", controls: 114, status: "available" },
    { name: "SOC 2", industry: "Technology", controls: 64, status: "available" },
    { name: "FERPA", industry: "Education", controls: 25, status: "available" },
    { name: "SOX", industry: "Finance", controls: 30, status: "available" },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading compliance packs...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Shield} title="Compliance Packs" description="Industry-specific compliance frameworks" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {packs.map((pack, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform cursor-pointer">
              <div className="flex items-center justify-between mb-3">
                <h3 className="text-white font-medium">{pack.name}</h3>
                <span className="px-2 py-0.5 bg-purple-500/20 text-purple-400 rounded text-xs">{pack.industry}</span>
              </div>
              <div className="text-sm text-slate-400 mb-3">{pack.controls} controls</div>
              <button className="w-full py-2 bg-purple-500/20 text-purple-400 rounded text-sm hover:bg-purple-500/30 flex items-center justify-center gap-1">
                <Shield className="h-3 w-3" /> Activate
              </button>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
