"use client"

import { Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer, Tooltip } from "recharts"

interface RadarData {
  logic: number
  writing: number
  coding: number
  memory: number
  decision_making: number
  communication: number
}

export function RadarChartComponent({ data }: { data: RadarData }) {
  const chartData = [
    { subject: "Logic", value: data.logic, fullMark: 100 },
    { subject: "Writing", value: data.writing, fullMark: 100 },
    { subject: "Coding", value: data.coding, fullMark: 100 },
    { subject: "Memory", value: data.memory, fullMark: 100 },
    { subject: "Decision", value: data.decision_making, fullMark: 100 },
    { subject: "Communication", value: data.communication, fullMark: 100 },
  ]

  return (
    <ResponsiveContainer width="100%" height={300}>
      <RadarChart data={chartData}>
        <PolarGrid stroke="rgba(255,255,255,0.1)" />
        <PolarAngleAxis
          dataKey="subject"
          tick={{ fill: "hsl(240, 5%, 64.9%)", fontSize: 12 }}
        />
        <PolarRadiusAxis
          angle={30}
          domain={[0, 100]}
          tick={{ fill: "hsl(240, 5%, 64.9%)", fontSize: 10 }}
        />
        <Tooltip
          contentStyle={{
            backgroundColor: "hsl(240, 10%, 3.9%)",
            border: "1px solid rgba(255,255,255,0.1)",
            borderRadius: "8px",
            color: "white",
          }}
        />
        <Radar
          name="Score"
          dataKey="value"
          stroke="#a855f7"
          fill="#a855f7"
          fillOpacity={0.3}
        />
      </RadarChart>
    </ResponsiveContainer>
  )
}
