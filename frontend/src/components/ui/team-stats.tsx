"use client"

import { motion } from "framer-motion"
import { Users, TrendingUp, TrendingDown, Brain } from "lucide-react"
import { StatCard } from "./stat-card"

interface TeamStatsProps {
  memberCount: number
  avgScore: number
  scoreChange: number
  avgDependence: number
  dependenceChange: number
  totalReps: number
}

export function TeamStats({
  memberCount,
  avgScore,
  scoreChange,
  avgDependence,
  dependenceChange,
  totalReps,
}: TeamStatsProps) {
  return (
    <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
      <StatCard
        icon={Users}
        label="Team Members"
        value={memberCount}
        iconColor="text-purple-400"
      />
      <StatCard
        icon={TrendingUp}
        label="Avg Team Score"
        value={avgScore.toFixed(1)}
        change={{ value: scoreChange, positive: true }}
        iconColor="text-emerald-400"
      />
      <StatCard
        icon={TrendingDown}
        label="Avg AI Dependence"
        value={`${avgDependence}%`}
        change={{ value: dependenceChange, positive: false }}
        iconColor="text-yellow-400"
      />
      <StatCard
        icon={Brain}
        label="Total Reps This Month"
        value={totalReps}
        iconColor="text-blue-400"
      />
    </div>
  )
}
