"use client"

import { cn } from "@/lib/utils"
import { LucideIcon } from "lucide-react"

interface PageHeaderProps {
  title: string
  description?: string
  icon?: LucideIcon
  iconColor?: string
  action?: React.ReactNode
  className?: string
}

export function PageHeader({ title, description, icon: Icon, iconColor = "text-purple-400", action, className }: PageHeaderProps) {
  return (
    <div className={cn("flex items-center justify-between mb-8", className)}>
      <div>
        <div className="flex items-center gap-3">
          {Icon && (
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-purple-500/20 to-blue-500/20 flex items-center justify-center border border-white/10">
              <Icon className={cn("w-5 h-5", iconColor)} />
            </div>
          )}
          <h1 className="text-3xl font-bold">{title}</h1>
        </div>
        {description && (
          <p className="text-muted-foreground mt-1 ml-13">{description}</p>
        )}
      </div>
      {action && <div>{action}</div>}
    </div>
  )
}
