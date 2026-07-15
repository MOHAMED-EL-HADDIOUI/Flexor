"use client"

import { cn } from "@/lib/utils"

interface ToggleSwitchProps {
  label: string
  description: string
  defaultChecked?: boolean
  className?: string
}

export function ToggleSwitch({ label, description, defaultChecked = true, className }: ToggleSwitchProps) {
  return (
    <div className={cn("flex items-center justify-between", className)}>
      <div>
        <div className="text-sm font-medium">{label}</div>
        <div className="text-xs text-muted-foreground">{description}</div>
      </div>
      <label className="relative inline-flex items-center cursor-pointer">
        <input type="checkbox" defaultChecked={defaultChecked} className="sr-only peer" />
        <div className="w-11 h-6 bg-white/10 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-purple-600" />
      </label>
    </div>
  )
}
