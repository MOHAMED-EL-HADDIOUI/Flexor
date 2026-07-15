"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Layout, Rocket, BookOpen, Layers } from "lucide-react"

export default function PlatformPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Layout} title="Platform Engineering" description="Internal Developer Platform & self-service infrastructure" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <GlassCard><div className="text-2xl font-bold text-purple-400">24</div><div className="text-sm text-slate-400">Services</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">4</div><div className="text-sm text-slate-400">Golden Paths</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-white">3</div><div className="text-sm text-slate-400">Environments</div></GlassCard>
          <GlassCard><div className="text-2xl font-bold text-emerald-400">99.9%</div><div className="text-sm text-slate-400">Platform Uptime</div></GlassCard>
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Golden Path Templates</h3>
          <div className="space-y-2">
            {[{name:"Web Service",stack:"FastAPI+React",db:"PostgreSQL"},{name:"Data Pipeline",stack:"Python+Spark",db:"ClickHouse"},{name:"API Gateway",stack:"Kong+Envoy",db:"Redis"},{name:"ML Service",stack:"FastAPI+Torch",db:"PostgreSQL+S3"}].map((t,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Layers className="h-4 w-4 text-purple-400" />
                <div className="flex-1"><div className="text-white text-sm">{t.name}</div><div className="text-slate-400 text-xs">{t.stack} • {t.db}</div></div>
                <button className="text-purple-400 text-xs hover:text-purple-300">Use Template</button>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
