"use client"

import Link from "next/link"
import { ArrowRight } from "lucide-react"
import { cn } from "@/lib/utils"

interface CTASectionProps {
  title: string
  subtitle: string
  cta: string
  ctaHref: string
  className?: string
}

export function CTASection({ title, subtitle, cta, ctaHref, className }: CTASectionProps) {
  return (
    <section className={cn("py-20 px-4 sm:px-6 lg:px-8", className)}>
      <div className="max-w-4xl mx-auto text-center">
        <div className="glass-card p-12 glow-border">
          <h2 className="text-3xl md:text-4xl font-bold mb-4">{title}</h2>
          <p className="text-muted-foreground text-lg mb-8">{subtitle}</p>
          <Link
            href={ctaHref}
            className="inline-flex items-center gap-2 px-8 py-3 bg-purple-600 hover:bg-purple-700 text-white rounded-xl font-medium transition-all hover:shadow-[0_0_20px_rgba(168,85,247,0.4)]"
          >
            {cta}
            <ArrowRight className="w-5 h-5" />
          </Link>
        </div>
      </div>
    </section>
  )
}
