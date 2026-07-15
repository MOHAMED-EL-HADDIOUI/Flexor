"use client"

import { motion } from "framer-motion"
import { Lock, Award } from "lucide-react"
import { cn } from "@/lib/utils"

interface AchievementCardProps {
  title: string
  description: string
  icon?: string
  unlocked?: boolean
  unlockedAt?: string
  requirement?: string
  className?: string
}

export function AchievementCard({
  title,
  description,
  icon,
  unlocked = false,
  unlockedAt,
  requirement,
  className,
}: AchievementCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      whileHover={{ scale: 1.05 }}
      className={cn(
        "glass-card p-5 transition-all",
        unlocked ? "glow-border" : "opacity-60",
        className
      )}
    >
      <div className="flex items-center gap-3 mb-3">
        <span className="text-4xl">{icon}</span>
        {!unlocked && <Lock className="w-5 h-5 text-muted-foreground" />}
      </div>
      <h3 className="font-semibold mb-1">{title}</h3>
      <p className="text-sm text-muted-foreground">{description}</p>
      {unlocked && unlockedAt && (
        <div className="text-xs text-purple-400 mt-3">
          Unlocked {new Date(unlockedAt).toLocaleDateString()}
        </div>
      )}
      {!unlocked && requirement && (
        <div className="text-xs text-muted-foreground mt-3">
          Requirement: {requirement}
        </div>
      )}
    </motion.div>
  )
}
