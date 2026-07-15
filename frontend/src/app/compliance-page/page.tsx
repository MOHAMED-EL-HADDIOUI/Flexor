"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Shield, Check, AlertTriangle } from "lucide-react"

export default function CompliancePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading compliance...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Shield} title="Compliance & Governance" description="Enterprise compliance management" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
          {[
            { name: "ISO 27001", status: "compliant", lastAudit: "Jan 2026" },
            { name: "SOC 2", status: "compliant", lastAudit: "Feb 2026" },
            { name: "GDPR", status: "compliant", lastAudit: "Mar 2026" },
            { name: "HIPAA", status: "ready", lastAudit: "Jan 2026" },
          ].map((item, i) => (
            <GlassCard key={i}>
              <div className="flex items-center gap-2 mb-2">
                <Shield className="h-4 w-4 text-purple-400" />
                <span className="text-sm text-slate-400">{item.name}</span>
              </div>
              <div className="flex items-center gap-1">
                <Check className="h-4 w-4 text-emerald-400" />
                <span className="text-lg font-bold text-emerald-400 capitalize">{item.status}</span>
              </div>
              <div className="text-xs text-slate-500 mt-1">Last audit: {item.lastAudit}</div>
            </GlassCard>
          ))}
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Compliance Policies</h3>
          <div className="space-y-2">
            {["Data Retention", "Access Control", "Encryption", "Audit Logging", "Privacy Protection"].map((policy, i) => (
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Check className="h-4 w-4 text-emerald-400" />
                <span className="text-white text-sm">{policy}</span>
                <span className="ml-auto text-xs text-emerald-400">Active</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
