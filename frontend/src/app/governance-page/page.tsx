"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Shield, Check, AlertTriangle, FileText } from "lucide-react"

export default function GovernancePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading governance...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Shield} title="Data Governance" description="Data catalog, compliance, and retention" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <GlassCard><div className="flex items-center gap-2 mb-2"><Check className="h-4 w-4 text-emerald-400" /><span className="text-sm text-slate-400">GDPR Status</span></div><div className="text-lg font-bold text-emerald-400">Compliant</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><FileText className="h-4 w-4 text-blue-400" /><span className="text-sm text-slate-400">Data Assets</span></div><div className="text-lg font-bold text-white">156</div></GlassCard>
          <GlassCard><div className="flex items-center gap-2 mb-2"><AlertTriangle className="h-4 w-4 text-amber-400" /><span className="text-sm text-slate-400">Policy Violations</span></div><div className="text-lg font-bold text-white">0</div></GlassCard>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-3">Retention Policies</h3>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between"><span className="text-slate-400">User Data</span><span className="text-white">7 years (anonymize)</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Telemetry</span><span className="text-white">1 year (delete)</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Audit Logs</span><span className="text-white">3 years (archive)</span></div>
            </div>
          </GlassCard>

          <GlassCard>
            <h3 className="text-lg font-semibold text-white mb-3">Compliance</h3>
            <div className="space-y-2 text-sm">
              <div className="flex items-center gap-2"><Check className="h-4 w-4 text-emerald-400" /><span className="text-slate-300">Data export available</span></div>
              <div className="flex items-center gap-2"><Check className="h-4 w-4 text-emerald-400" /><span className="text-slate-300">Deletion available</span></div>
              <div className="flex items-center gap-2"><Check className="h-4 w-4 text-emerald-400" /><span className="text-slate-300">Consent management</span></div>
              <div className="flex items-center gap-2"><Check className="h-4 w-4 text-emerald-400" /><span className="text-slate-300">Audit trail active</span></div>
            </div>
          </GlassCard>
        </div>
      </div>
    </AppLayout>
  )
}
