"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Shield, Check, AlertTriangle, Scan } from "lucide-react"

export default function SecopsPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Shield} title="Security Operations" description="Vulnerability scanning, SBOM, compliance" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-emerald-400">0</div><div className="text-sm text-slate-400">Critical CVEs</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-amber-400">2</div><div className="text-sm text-slate-400">High CVEs</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">165</div><div className="text-sm text-slate-400">SBOM Components</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">92%</div><div className="text-sm text-slate-400">Compliance Rate</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Security Tools</h3>
          <div className="space-y-2">
            {[{name:"Vulnerability Scanner",desc:"CVE monitoring",status:"active"},{name:"Container Scanner",desc:"Image security",status:"active"},{name:"SBOM Generator",desc:"Dependency analysis",status:"active"},{name:"Secret Scanner",desc:"Credential detection",status:"active"},{name:"Compliance Scanner",desc:"Policy enforcement",status:"active"}].map((t,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Shield className="h-4 w-4 text-purple-400" />
                <div className="flex-1"><div className="text-white text-sm">{t.name}</div><div className="text-slate-400 text-xs">{t.desc}</div></div>
                <span className="text-emerald-400 text-xs">{t.status}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
