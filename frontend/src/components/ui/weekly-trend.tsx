"use client"

import { motion } from "framer-motion"
import { TrendChart } from "@/components/charts/TrendChart"
import { TrendingUp } from "lucide-react"
import type { TrendPoint } from "@/lib/types"

interface WeeklyTrendProps {
  data: TrendPoint[]
}

export function WeeklyTrend({ data }: WeeklyTrendProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20, rotateX: -5 }}
      animate={{ opacity: 1, y: 0, rotateX: 0 }}
      transition={{ delay: 0.6, duration: 0.6 }}
      className="card-3d"
    >
      <div className="card-3d-inner p-6">
        <div className="flex items-center gap-3 mb-4">
          <div className="p-2 rounded-lg bg-blue-500/20">
            <TrendingUp className="w-5 h-5 text-blue-400" />
          </div>
          <h3 className="font-semibold">Weekly Trend</h3>
        </div>
        {data.length > 0 ? (
          <TrendChart data={data} />
        ) : (
          <div className="h-[300px] flex items-center justify-center text-muted-foreground">
            <p>No trend data available</p>
          </div>
        )}
      </div>
    </motion.div>
  )
}
