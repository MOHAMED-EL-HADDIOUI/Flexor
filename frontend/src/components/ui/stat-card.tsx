"use client"

import { motion } from "framer-motion"
import { LucideIcon } from "lucide-react"
import { cn } from "@/lib/utils"

interface StatCardProps {
  icon: LucideIcon
  label: string
  value: string | number
  change?: {
    value: number
    positive: boolean
  }
  iconColor?: string
  className?: string
}

export function StatCard({ icon: Icon, label, value, change, iconColor = "text-purple-400", className }: StatCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className={cn("glass-card p-5", className)}
    >
      <Icon className={cn("w-6 h-6 mb-2", iconColor)} />
      <div className="text-2xl font-bold">{value}</div>
      <div className="text-sm text-muted-foreground">{label}</div>
      {change && (
        <div className={cn("text-xs mt-1", change.positive ? "text-emerald-400" : "text-red-400")}>
          {change.positive ? "+" : ""}{change.value}%
        </div>
      )}
    </motion.div>
  )
}
