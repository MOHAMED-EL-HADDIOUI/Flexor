"use client"

import { Shield } from "lucide-react"
import { cn } from "@/lib/utils"

interface PrivacyNoticeProps {
  className?: string
}

export function PrivacyNotice({ className }: PrivacyNoticeProps) {
  return (
    <div className={cn("glass-card p-6 border border-purple-500/20", className)}>
      <div className="flex items-center gap-2 mb-2">
        <Shield className="w-5 h-5 text-purple-400" />
        <h2 className="font-semibold">Privacy First</h2>
      </div>
      <p className="text-sm text-muted-foreground">
        Team managers can only see anonymous aggregate metrics. Individual answers, challenge submissions, and personal scores are never shared. Each team member&apos;s privacy is fully protected.
      </p>
    </div>
  )
}
