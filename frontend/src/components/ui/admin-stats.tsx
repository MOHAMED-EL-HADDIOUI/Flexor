"use client"

import { motion } from "framer-motion"
import { Users, Target, BarChart3, Settings } from "lucide-react"
import { StatCard } from "./stat-card"

interface AdminStatsProps {
  totalUsers: number
  totalChallenges: number
  totalAttempts: number
  avgScore: number
}

export function AdminStats({ totalUsers, totalChallenges, totalAttempts, avgScore }: AdminStatsProps) {
  return (
    <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
      <StatCard
        icon={Users}
        label="Total Users"
        value={totalUsers}
        iconColor="text-purple-400"
      />
      <StatCard
        icon={Target}
        label="Challenges"
        value={totalChallenges}
        iconColor="text-blue-400"
      />
      <StatCard
        icon={BarChart3}
        label="Total Attempts"
        value={totalAttempts}
        iconColor="text-emerald-400"
      />
      <StatCard
        icon={Settings}
        label="Avg Score"
        value={avgScore}
        iconColor="text-amber-400"
      />
    </div>
  )
}
