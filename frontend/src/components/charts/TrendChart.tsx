"use client"

import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from "recharts"

interface TrendPoint {
  date: string
  score: number
  challenges: number
}

export function TrendChart({ data }: { data: TrendPoint[] }) {
  const chartData = data.map((d) => ({
    ...d,
    label: new Date(d.date).toLocaleDateString("en-US", { weekday: "short" }),
  }))

  return (
    <ResponsiveContainer width="100%" height={300}>
      <LineChart data={chartData}>
        <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
        <XAxis
          dataKey="label"
          tick={{ fill: "hsl(240, 5%, 64.9%)", fontSize: 12 }}
          stroke="rgba(255,255,255,0.1)"
        />
        <YAxis
          tick={{ fill: "hsl(240, 5%, 64.9%)", fontSize: 12 }}
          stroke="rgba(255,255,255,0.1)"
          domain={[0, 100]}
        />
        <Tooltip
          contentStyle={{
            backgroundColor: "hsl(240, 10%, 3.9%)",
            border: "1px solid rgba(255,255,255,0.1)",
            borderRadius: "8px",
            color: "white",
          }}
        />
        <Line
          type="monotone"
          dataKey="score"
          stroke="#a855f7"
          strokeWidth={2}
          dot={{ fill: "#a855f7", strokeWidth: 2 }}
          activeDot={{ r: 6 }}
        />
      </LineChart>
    </ResponsiveContainer>
  )
}
