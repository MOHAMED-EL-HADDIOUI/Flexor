"use client"

import { motion } from "framer-motion"
import { RadarChartComponent } from "@/components/charts/RadarChart"
import { Brain } from "lucide-react"
import type { RadarData } from "@/lib/types"

interface CognitiveRadarProps {
  data: RadarData | null
}

export function CognitiveRadar({ data }: CognitiveRadarProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20, rotateX: -5 }}
      animate={{ opacity: 1, y: 0, rotateX: 0 }}
      transition={{ delay: 0.5, duration: 0.6 }}
      className="card-3d"
    >
      <div className="card-3d-inner p-6">
        <div className="flex items-center gap-3 mb-4">
          <div className="p-2 rounded-lg bg-purple-500/20">
            <Brain className="w-5 h-5 text-purple-400" />
          </div>
          <h3 className="font-semibold">Cognitive Radar</h3>
        </div>
        {data ? (
          <RadarChartComponent data={data} />
        ) : (
          <div className="h-[300px] flex items-center justify-center text-muted-foreground">
            <p>No data available yet</p>
          </div>
        )}
      </div>
    </motion.div>
  )
}
