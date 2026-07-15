"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Settings, Check, AlertTriangle, Wrench } from "lucide-react"

export default function InfrastructurePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Settings} title="Infrastructure as Code" description="AI-generated infrastructure" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">5</div><div className="text-sm text-slate-400">IaC Formats</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">42</div><div className="text-sm text-slate-400">Generated Files</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">0</div><div className="text-sm text-slate-400">Drift Detected</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">100%</div><div className="text-sm text-slate-400">Validation Pass</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Supported Formats</h3>
          <div className="space-y-2">
            {[{name:"Terraform",ext:".tf",cmd:"plan/apply"},{name:"Helm",ext:".yaml",cmd:"install/upgrade"},{name:"Kubernetes",ext:".yaml",cmd:"apply/rollout"},{name:"CloudFormation",ext:".yaml",cmd:"create/update"},{name:"Pulumi",ext:".ts",cmd:"up/destroy"}].map((f,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Wrench className="h-4 w-4 text-purple-400" />
                <div className="flex-1"><div className="text-white text-sm">{f.name}</div><div className="text-slate-400 text-xs">{f.ext} • {f.cmd}</div></div>
                <Check className="h-4 w-4 text-emerald-400" />
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
