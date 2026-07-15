"use client"

import { motion } from "framer-motion"
import { Brain, Shield, AlertTriangle, Zap } from "lucide-react"
import { cn } from "@/lib/utils"

interface AIMeterProps {
  score: number
  label?: string
  showLabel?: boolean
  className?: string
}

const getMeterConfig = (score: number) => {
  if (score < 25) return { bar: "from-emerald-500 to-emerald-400", text: "text-emerald-400", label: "Healthy", icon: Shield, glow: "shadow-emerald-500/30" }
  if (score < 50) return { bar: "from-blue-500 to-cyan-400", text: "text-blue-400", label: "Balanced", icon: Brain, glow: "shadow-blue-500/30" }
  if (score < 75) return { bar: "from-yellow-500 to-orange-400", text: "text-yellow-400", label: "Dependent", icon: AlertTriangle, glow: "shadow-yellow-500/30" }
  return { bar: "from-red-500 to-pink-400", text: "text-red-400", label: "Over-Reliant", icon: Zap, glow: "shadow-red-500/30" }
}

export function AIMeter({ score, label, showLabel = true, className }: AIMeterProps) {
  const config = getMeterConfig(score)
  const Icon = config.icon

  return (
    <div className={cn("glass-card p-6", className)}>
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-3">
          <div className={cn("p-2 rounded-lg bg-white/10", config.text)}>
            <Icon className="w-5 h-5" />
          </div>
          <div>
            <h3 className="font-semibold">AI Dependence Meter</h3>
            <p className="text-sm text-muted-foreground">How much you rely on AI assistance</p>
          </div>
        </div>
        {showLabel && (
          <div className={cn("px-3 py-1 rounded-full text-sm font-medium bg-white/10", config.text)}>
            {label || config.label}
          </div>
        )}
      </div>

      {/* Progress bar */}
      <div className="relative">
        <div className="w-full h-4 bg-white/5 rounded-full overflow-hidden">
          <motion.div
            initial={{ width: 0 }}
            animate={{ width: `${score}%` }}
            transition={{ duration: 1.2, ease: [0.4, 0, 0.2, 1] }}
            className={cn("h-full rounded-full bg-gradient-to-r shadow-lg", config.bar, config.glow)}
          />
        </div>

        {/* Score indicator */}
        <motion.div
          initial={{ left: 0 }}
          animate={{ left: `${score}%` }}
          transition={{ duration: 1.2, ease: [0.4, 0, 0.2, 1] }}
          className="absolute top-1/2 -translate-y-1/2 -translate-x-1/2"
        >
          <div className={cn("w-6 h-6 rounded-full bg-white shadow-lg flex items-center justify-center", config.glow)}>
            <div className={cn("w-3 h-3 rounded-full bg-gradient-to-r", config.bar)} />
          </div>
        </motion.div>
      </div>

      {/* Labels */}
      <div className="flex justify-between mt-3 text-xs text-muted-foreground">
        <span>Independent</span>
        <span>Balanced</span>
        <span>Dependent</span>
      </div>
    </div>
  )
}
