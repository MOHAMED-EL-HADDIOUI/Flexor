"use client"

import { HelpCircle } from "lucide-react"

export function CoachHeader() {
  return (
    <div className="glass-card p-4 mb-6 flex items-center gap-3">
      <div className="w-10 h-10 rounded-full bg-purple-500/20 flex items-center justify-center">
        <HelpCircle className="w-5 h-5 text-purple-400" />
      </div>
      <div>
        <div className="font-medium text-sm">AI Coach</div>
        <div className="text-xs text-muted-foreground">Socratic method - I ask questions, you find answers</div>
      </div>
      <div className="ml-auto flex items-center gap-1 text-xs text-emerald-400">
        <div className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
        Active
      </div>
    </div>
  )
}
