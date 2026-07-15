"use client"

import { TrendChart } from "@/components/charts/TrendChart"
import { motion } from "framer-motion"

interface TrendPoint {
  date: string
  score: number
  challenges: number
}

interface TrendChartsProps {
  weekly: TrendPoint[]
  monthly: TrendPoint[]
}

export function TrendCharts({ weekly, monthly }: TrendChartsProps) {
  return (
    <>
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.4 }}
        className="glass-card p-6 mb-8"
      >
        <h3 className="font-semibold mb-4">Weekly Score Trend</h3>
        <TrendChart data={weekly} />
      </motion.div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.5 }}
        className="glass-card p-6"
      >
        <h3 className="font-semibold mb-4">Monthly Score Trend</h3>
        <TrendChart data={monthly} />
      </motion.div>
    </>
  )
}
