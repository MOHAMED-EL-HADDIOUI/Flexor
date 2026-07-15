"use client"

import Link from "next/link"
import { cn } from "@/lib/utils"

interface ResultActionsProps {
  challengeId: string
  className?: string
}

export function ResultActions({ challengeId, className }: ResultActionsProps) {
  return (
    <div className={cn("flex gap-4", className)}>
      <Link
        href="/challenges"
        className="flex-1 py-3 text-center bg-white/5 hover:bg-white/10 rounded-xl font-medium border border-white/10 transition-colors"
      >
        Try Another Challenge
      </Link>
      <Link
        href="/dashboard"
        className="flex-1 py-3 text-center bg-purple-600 hover:bg-purple-700 text-white rounded-xl font-medium transition-colors"
      >
        Back to Dashboard
      </Link>
    </div>
  )
}
