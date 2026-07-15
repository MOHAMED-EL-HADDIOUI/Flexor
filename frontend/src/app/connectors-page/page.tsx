"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Link2, Plus, Check, ExternalLink } from "lucide-react"

export default function ConnectorsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const connectors = [
    { name: "Salesforce CRM", type: "crm", features: ["Contacts", "Deals", "Activities"], connected: false },
    { name: "SAP ERP", type: "erp", features: ["Orders", "Inventory", "Finance"], connected: false },
    { name: "Workday HR", type: "hr", features: ["Employees", "Payroll"], connected: false },
    { name: "AWS S3", type: "cloud_storage", features: ["Files", "Folders"], connected: false },
    { name: "PostgreSQL", type: "database", features: ["Queries", "Schemas"], connected: false },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading connectors...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Link2} title="Connectors" description="Connect external systems" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {connectors.map((conn, i) => (
            <GlassCard key={i} className="hover:scale-[1.02] transition-transform">
              <div className="flex items-center justify-between mb-3">
                <h3 className="text-white font-medium">{conn.name}</h3>
                {conn.connected ? <span className="px-2 py-0.5 bg-emerald-500/20 text-emerald-400 rounded text-xs flex items-center gap-1"><Check className="h-3 w-3" /> Connected</span> : <button className="px-3 py-1 bg-purple-500/20 text-purple-400 rounded text-xs hover:bg-purple-500/30 flex items-center gap-1">Connect <ExternalLink className="h-3 w-3" /></button>}
              </div>
              <div className="flex flex-wrap gap-1">
                {conn.features.map((f, j) => (
                  <span key={j} className="px-2 py-0.5 bg-slate-800 text-slate-400 rounded text-xs">{f}</span>
                ))}
              </div>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
