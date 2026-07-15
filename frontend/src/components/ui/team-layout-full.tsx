"use client"

import { TeamStats } from "./team-stats"
import { TeamAlerts } from "./team-alerts"
import { PrivacyNotice } from "./privacy-notice"
import { PageHeader } from "./page-header"
import { Users } from "lucide-react"

interface TeamLayoutFullProps {
  stats: {
    memberCount: number
    avgScore: number
    scoreChange: number
    avgDependence: number
    dependenceChange: number
    totalReps: number
  }
  alerts: Array<{
    type: "positive" | "negative"
    title: string
    description: string
  }>
}

export function TeamLayoutFull({ stats, alerts }: TeamLayoutFullProps) {
  return (
    <>
      <PageHeader
        title="Team Dashboard"
        description="Anonymous team metrics - no personal answers visible"
        icon={Users}
      />
      <TeamStats {...stats} />
      <TeamAlerts alerts={alerts} />
      <PrivacyNotice />
    </>
  )
}
