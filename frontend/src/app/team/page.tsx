"use client"

import { TeamLayoutFull } from "@/components/ui/team-layout-full"

const mockStats = {
  memberCount: 12,
  avgScore: 74.2,
  scoreChange: 3.1,
  avgDependence: 42,
  dependenceChange: 5,
  totalReps: 156,
}

const mockAlerts = [
  {
    type: "positive" as const,
    title: "Coding independence improving",
    description: "Team coding scores increased 12% this month",
  },
  {
    type: "negative" as const,
    title: "Writing skills decreasing",
    description: "Consider assigning writing challenges to the team",
  },
]

export default function TeamPage() {
  return <TeamLayoutFull stats={mockStats} alerts={mockAlerts} />
}
