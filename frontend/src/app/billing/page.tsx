"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { CreditCard, Check, ArrowRight } from "lucide-react"

export default function BillingPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    setLoading(false)
  }, [router])

  const plans = [
    { name: "Free", price: 0, features: ["3 challenges/week", "Basic scoring", "Community access"], current: true },
    { name: "Pro", price: 19, features: ["Unlimited challenges", "AI Coach", "Advanced analytics", "Priority support"], current: false },
    { name: "Enterprise", price: 99, features: ["Everything in Pro", "Team management", "Custom integrations", "Dedicated support", "SSO"], current: false },
  ]

  if (loading) return <AppLayout><div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading billing...</div></div></AppLayout>

  return (
    <AppLayout>
      <PageHeader icon={CreditCard} title="Billing" description="Manage your subscription and usage" />
      <div className="p-6 max-w-4xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {plans.map((plan) => (
            <GlassCard key={plan.name} className={`relative ${plan.current ? "ring-2 ring-purple-500" : ""}`}>
              {plan.current && <div className="absolute -top-3 left-1/2 -translate-x-1/2 px-3 py-0.5 bg-purple-500 text-white text-xs rounded-full">Current</div>}
              <h3 className="text-white font-semibold text-lg mb-2">{plan.name}</h3>
              <div className="text-3xl font-bold text-white mb-4">${plan.price}<span className="text-sm text-slate-400">/mo</span></div>
              <ul className="space-y-2 mb-4">
                {plan.features.map((f, i) => (
                  <li key={i} className="flex items-center gap-2 text-sm text-slate-300">
                    <Check className="h-4 w-4 text-emerald-400" /> {f}
                  </li>
                ))}
              </ul>
              <button className={`w-full py-2 rounded-lg text-sm font-medium transition-colors ${plan.current ? "bg-slate-700 text-slate-400" : "bg-purple-500 text-white hover:bg-purple-600"}`}>
                {plan.current ? "Current Plan" : "Upgrade"}
              </button>
            </GlassCard>
          ))}
        </div>
      </div>
    </AppLayout>
  )
}
