"use client"
import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { Cloud, Server, Database, Globe } from "lucide-react"

export default function CloudPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)
  useEffect(() => { if (!localStorage.getItem("token")) { router.push("/login"); return } setLoading(false) }, [router])
  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading...</div></div></AppLayout>
  return (
    <AppLayout>
      <PageHeader icon={Cloud} title="Cloud Operations" description="Multi-cloud infrastructure management" />
      <div className="p-6 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          {[{name:"AWS",services:6,regions:3,cost:"$6,200"},{name:"Azure",services:6,regions:3,cost:"$4,100"},{name:"GCP",services:6,regions:3,cost:"$2,200"}].map((p,i)=>(
            <GlassCard key={i}>
              <div className="flex items-center gap-2 mb-3"><Cloud className="h-5 w-5 text-purple-400" /><h3 className="text-white font-medium">{p.name}</h3></div>
              <div className="space-y-1 text-sm">
                <div className="flex justify-between"><span className="text-slate-400">Services</span><span className="text-white">{p.services}</span></div>
                <div className="flex justify-between"><span className="text-slate-400">Regions</span><span className="text-white">{p.regions}</span></div>
                <div className="flex justify-between"><span className="text-slate-400">Monthly Cost</span><span className="text-white">{p.cost}</span></div>
              </div>
            </GlassCard>
          ))}
        </div>
        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Infrastructure Inventory</h3>
          <div className="space-y-2">
            {[{type:"Compute",count:48,status:"healthy"},{type:"Storage",count:12,status:"healthy"},{type:"Databases",count:8,status:"healthy"},{type:"Load Balancers",count:4,status:"healthy"}].map((r,i)=>(
              <div key={i} className="flex items-center gap-3 p-2 bg-slate-800/50 rounded">
                <Server className="h-4 w-4 text-purple-400" />
                <span className="text-white text-sm flex-1">{r.type}</span>
                <span className="text-slate-400 text-sm">{r.count}</span>
                <span className="text-emerald-400 text-xs">{r.status}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      </div>
    </AppLayout>
  )
}
