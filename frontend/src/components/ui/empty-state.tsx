"use client"

import { LucideIcon } from "lucide-react"
import { cn } from "@/lib/utils"
import { motion } from "framer-motion"

interface EmptyStateProps {
  icon: LucideIcon
  title: string
  description: string
  action?: {
    label: string
    onClick: () => void
  }
  secondaryAction?: {
    label: string
    onClick: () => void
  }
  tips?: string[]
  className?: string
}

export function EmptyState({
  icon: Icon,
  title,
  description,
  action,
  secondaryAction,
  tips,
  className,
}: EmptyStateProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className={cn(
        "flex flex-col items-center justify-center py-16 px-6 text-center",
        className
      )}
    >
      {/* Icon */}
      <div className="relative mb-6">
        <div className="w-20 h-20 rounded-2xl bg-gradient-to-br from-purple-500/20 to-blue-500/20 flex items-center justify-center border border-white/10">
          <Icon className="w-10 h-10 text-purple-400" />
        </div>
        <div className="absolute -top-2 -right-2 w-6 h-6 rounded-full bg-blue-500/20 border border-white/10 flex items-center justify-center">
          <span className="text-xs text-blue-400">0</span>
        </div>
      </div>

      {/* Title */}
      <h3 className="text-xl font-semibold mb-2">{title}</h3>

      {/* Description */}
      <p className="text-sm text-muted-foreground max-w-md mb-6">
        {description}
      </p>

      {/* Actions */}
      <div className="flex items-center gap-3">
        {action && (
          <button
            onClick={action.onClick}
            className="btn-neon"
          >
            <span>{action.label}</span>
          </button>
        )}
        {secondaryAction && (
          <button
            onClick={secondaryAction.onClick}
            className="px-4 py-2 text-sm font-medium text-muted-foreground hover:text-foreground bg-white/5 hover:bg-white/10 rounded-lg transition-colors border border-white/10"
          >
            {secondaryAction.label}
          </button>
        )}
      </div>

      {/* Tips */}
      {tips && tips.length > 0 && (
        <div className="mt-8 w-full max-w-sm">
          <p className="text-xs font-medium text-muted-foreground mb-3">Tips</p>
          <div className="space-y-2">
            {tips.map((tip, i) => (
              <div
                key={i}
                className="flex items-start gap-2 text-xs text-muted-foreground"
              >
                <span className="text-purple-400 mt-0.5">•</span>
                <span>{tip}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </motion.div>
  )
}

// ─── Specific Empty States ───────────────────────────────

export function ChallengesEmptyState({ onBrowse }: { onBrowse: () => void }) {
  return (
    <EmptyState
      icon={require("lucide-react").Target}
      title="No challenges yet"
      description="Start your cognitive fitness journey by taking on your first challenge."
      action={{ label: "Browse Challenges", onClick: onBrowse }}
      tips={[
        "Challenges are short mental exercises",
        "Complete daily reps to build streaks",
        "Different categories train different skills",
      ]}
    />
  )
}

export function AchievementsEmptyState({ onBrowse }: { onBrowse: () => void }) {
  return (
    <EmptyState
      icon={require("lucide-react").Award}
      title="No achievements unlocked"
      description="Keep completing challenges to unlock achievements and earn XP."
      action={{ label: "Start a Challenge", onClick: onBrowse }}
      tips={[
        "Complete your first challenge for the First Step badge",
        "Maintain a 7-day streak for the Fire Starter",
        "Score 90+ on 10 critical thinking challenges",
      ]}
    />
  )
}

export function NotificationsEmptyState() {
  return (
    <EmptyState
      icon={require("lucide-react").Bell}
      title="All caught up!"
      description="No new notifications. Keep up the great work!"
      tips={[
        "You'll get reminders for daily reps",
        "Streak warnings appear when you're at risk",
        "Achievement notifications pop up when you earn them",
      ]}
    />
  )
}
