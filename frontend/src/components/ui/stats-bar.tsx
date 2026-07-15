"use client"

import { motion } from "framer-motion"
import { cn } from "@/lib/utils"

interface StatsBarProps {
  stats: Array<{
    label: string
    value: string | number
  }>
  className?: string
}

export function StatsBar({ stats, className }: StatsBarProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 40 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6, delay: 0.2 }}
      className={cn("grid grid-cols-3 gap-8 max-w-lg mx-auto", className)}
    >
      {stats.map((stat) => (
        <div key={stat.label} className="text-center">
          <div className="text-3xl font-bold gradient-text">{stat.value}</div>
          <div className="text-sm text-muted-foreground">{stat.label}</div>
        </div>
      ))}
    </motion.div>
  )
}
