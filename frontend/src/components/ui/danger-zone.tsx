"use client"

import { LogOut } from "lucide-react"
import { cn } from "@/lib/utils"

interface DangerZoneProps {
  onLogout: () => void
  className?: string
}

export function DangerZone({ onLogout, className }: DangerZoneProps) {
  return (
    <div className={cn("glass-card p-6 border border-red-500/20", className)}>
      <h2 className="font-semibold text-red-400 mb-4">Danger Zone</h2>
      <div className="flex items-center justify-between">
        <div>
          <div className="text-sm font-medium">Sign Out</div>
          <div className="text-xs text-muted-foreground">Sign out of your account on this device</div>
        </div>
        <button
          onClick={onLogout}
          className="flex items-center gap-2 px-4 py-2 bg-red-500/10 hover:bg-red-500/20 text-red-400 rounded-lg text-sm font-medium transition-colors"
        >
          <LogOut className="w-4 h-4" />
          Sign Out
        </button>
      </div>
    </div>
  )
}
