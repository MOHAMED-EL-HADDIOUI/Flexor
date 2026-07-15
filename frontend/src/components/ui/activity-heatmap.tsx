"use client"

import { Clock, Flame, Calendar } from "lucide-react"
import { motion } from "framer-motion"
import { HeatmapChart } from "@/components/charts/HeatmapChart"
import type { HeatmapDay } from "@/lib/types"

interface ActivityHeatmapProps {
  data: HeatmapDay[]
  totalActiveDays: number
  longestStreak: number
}

export function ActivityHeatmap({ data, totalActiveDays, longestStreak }: ActivityHeatmapProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20, rotateX: -5 }}
      animate={{ opacity: 1, y: 0, rotateX: 0 }}
      transition={{ delay: 0.7, duration: 0.6 }}
      className="card-3d"
    >
      <div className="card-3d-inner p-6">
        {/* Header */}
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center gap-3">
            <div className="p-2 rounded-lg bg-cyan-500/20">
              <Calendar className="w-5 h-5 text-cyan-400" />
            </div>
            <h3 className="font-semibold">Activity Heatmap</h3>
          </div>
          <div className="flex items-center gap-4 text-sm">
            <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-white/5 border border-white/10">
              <Clock className="w-4 h-4 text-cyan-400" />
              <span className="stat-value">{totalActiveDays}</span>
              <span className="text-muted-foreground">days</span>
            </div>
            <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-orange-500/10 border border-orange-500/20">
              <Flame className="w-4 h-4 text-orange-400" />
              <span className="stat-value">{longestStreak}</span>
              <span className="text-muted-foreground">streak</span>
            </div>
          </div>
        </div>

        {/* Heatmap */}
        <HeatmapChart data={data} />

        {/* Legend */}
        <div className="flex items-center justify-center gap-2 mt-4 text-xs text-muted-foreground">
          <span>Less</span>
          {[0.05, 0.2, 0.4, 0.6, 0.8].map((opacity, i) => (
            <div
              key={i}
              className="w-3 h-3 rounded-sm"
              style={{ backgroundColor: `rgba(139, 92, 246, ${opacity})` }}
            />
          ))}
          <span>More</span>
        </div>
      </div>
    </motion.div>
  )
}
