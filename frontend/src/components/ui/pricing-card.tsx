"use client"

import Link from "next/link"
import { Check } from "lucide-react"
import { cn } from "@/lib/utils"

interface PricingCardProps {
  name: string
  price: string
  period: string
  description: string
  features: string[]
  cta: string
  popular?: boolean
  className?: string
}

export function PricingCard({
  name,
  price,
  period,
  description,
  features,
  cta,
  popular = false,
  className,
}: PricingCardProps) {
  return (
    <div
      className={cn(
        "glass-card p-8",
        popular && "glow-border ring-2 ring-purple-500/30 relative",
        className
      )}
    >
      {popular && (
        <div className="absolute -top-3 left-1/2 -translate-x-1/2 px-4 py-1 bg-purple-600 text-white text-xs font-medium rounded-full">
          Most Popular
        </div>
      )}
      <h3 className="text-xl font-bold">{name}</h3>
      <p className="text-sm text-muted-foreground mt-1 mb-4">{description}</p>
      <div className="mb-6">
        <span className="text-4xl font-bold">{price}</span>
        <span className="text-muted-foreground text-sm">/{period}</span>
      </div>
      <ul className="space-y-3 mb-8">
        {features.map((f) => (
          <li key={f} className="flex items-center gap-2 text-sm">
            <Check className="w-4 h-4 text-purple-400 shrink-0" />
            {f}
          </li>
        ))}
      </ul>
      <Link
        href="/register"
        className={cn(
          "block w-full text-center py-3 rounded-xl font-medium transition-all",
          popular
            ? "bg-purple-600 hover:bg-purple-700 text-white hover:shadow-[0_0_20px_rgba(168,85,247,0.4)]"
            : "bg-white/5 hover:bg-white/10 border border-white/10"
        )}
      >
        {cta}
      </Link>
    </div>
  )
}
