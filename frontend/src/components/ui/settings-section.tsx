"use client"

import { LucideIcon } from "lucide-react"
import { cn } from "@/lib/utils"

interface SettingsSectionProps {
  icon: LucideIcon
  title: string
  children: React.ReactNode
  className?: string
}

export function SettingsSection({ icon: Icon, title, children, className }: SettingsSectionProps) {
  return (
    <div className={cn("glass-card p-6", className)}>
      <div className="flex items-center gap-2 mb-4">
        <Icon className="w-5 h-5 text-purple-400" />
        <h2 className="font-semibold">{title}</h2>
      </div>
      {children}
    </div>
  )
}
