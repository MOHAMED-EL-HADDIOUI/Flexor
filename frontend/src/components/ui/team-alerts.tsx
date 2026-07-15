"use client"

import { TeamAlert } from "./team-alert"

interface TeamAlertsProps {
  alerts: Array<{
    type: "positive" | "negative"
    title: string
    description: string
  }>
}

export function TeamAlerts({ alerts }: TeamAlertsProps) {
  return (
    <div className="glass-card p-6 mb-8">
      <h2 className="font-semibold mb-4">Team Alerts</h2>
      <div className="space-y-3">
        {alerts.map((alert, i) => (
          <TeamAlert key={i} {...alert} />
        ))}
      </div>
    </div>
  )
}
