"use client"

import { motion } from "framer-motion"
import { Calendar, Flame, TrendingUp } from "lucide-react"
import { StatCard } from "./stat-card"

interface StreakStatsProps {
  activeDays: number
  currentStreak: number
  longestStreak: number
}

export function StreakStats({ activeDays, currentStreak, longestStreak }: StreakStatsProps) {
  return (
    <div className="grid grid-cols-3 gap-4 mb-8">
      <StatCard
        icon={Calendar}
        label="Active Days"
        value={activeDays}
        iconColor="text-purple-400"
      />
      <StatCard
        icon={Flame}
        label="Current Streak"
        value={currentStreak}
        iconColor="text-orange-400"
      />
      <StatCard
        icon={TrendingUp}
        label="Longest Streak"
        value={longestStreak}
        iconColor="text-emerald-400"
      />
    </div>
  )
}
