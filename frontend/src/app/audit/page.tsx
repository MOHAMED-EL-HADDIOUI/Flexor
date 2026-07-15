"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Shield, AlertTriangle, CheckCircle, Info } from "lucide-react"

export default function AuditPage() {
  const router = useRouter()
  const [logs, setLogs] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const getIcon = (severity: string) => {
    if (severity === "critical") return <AlertTriangle className="h-4 w-4 text-red-400" />
    if (severity === "warning") return <AlertTriangle className="h-4 w-4 text-amber-400" />
    if (severity === "success") return <CheckCircle className="h-4 w-4 text-emerald-400" />
    return <Info className="h-4 w-4 text-blue-400" />
  }

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading audit logs...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={Shield} title="Audit Logs" description="System activity and security audit trail" />
      <div className="p-6 max-w-4xl mx-auto">
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Recent Activity</h3>
          {logs.length === 0 ? (
            <div className="text-center py-8">
              <Shield className="h-12 w-12 text-slate-600 mx-auto mb-3" />
              <p className="text-slate-400 text-sm">No audit logs yet.</p>
            </div>
          ) : (
            <div className="space-y-2">
              {logs.map((log, i) => (
                <div key={i} className="flex items-start gap-3 p-3 bg-slate-800/50 rounded-lg">
                  {getIcon(log.severity)}
                  <div className="flex-1">
                    <div className="text-white text-sm">{log.action}</div>
                    <div className="text-slate-400 text-xs">{log.timestamp}</div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </GlassCard>
      </div>
    </AppLayout>
  )
}
