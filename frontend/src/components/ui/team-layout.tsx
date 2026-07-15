"use client"

import { TeamStats } from "./team-stats"
import { TeamAlerts } from "./team-alerts"
import { PrivacyNotice } from "./privacy-notice"

interface TeamLayoutProps {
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

export function TeamLayout({ stats, alerts }: TeamLayoutProps) {
  return (
    <>
      <TeamStats {...stats} />
      <TeamAlerts alerts={alerts} />
      <PrivacyNotice />
    </>
  )
}
