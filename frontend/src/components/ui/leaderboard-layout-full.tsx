"use client"

import { UserRank } from "./user-rank"
import { LeaderboardList } from "./leaderboard-list"
import { PeriodTabs } from "./period-tabs"
import { PageHeader } from "./page-header"
import { Trophy } from "lucide-react"
import type { LeaderboardEntry } from "@/lib/types"

interface LeaderboardLayoutFullProps {
  period: string
  entries: LeaderboardEntry[]
  userRank: number | null
  currentUserId?: string
  onPeriodChange: (period: string) => void
}

const periods = [
  { value: "daily", label: "Daily" },
  { value: "weekly", label: "Weekly" },
  { value: "monthly", label: "Monthly" },
  { value: "all_time", label: "All Time" },
]

export function LeaderboardLayoutFull({
  period,
  entries,
  userRank,
  currentUserId,
  onPeriodChange,
}: LeaderboardLayoutFullProps) {
  return (
    <>
      <PageHeader
        title="Leaderboard"
        description={`Top thinkers this ${period.replace("_", " ")}`}
        icon={Trophy}
      />

      <PeriodTabs
        periods={periods}
        selected={period}
        onChange={onPeriodChange}
        className="mb-6"
      />

      {userRank && <UserRank rank={userRank} />}

      <LeaderboardList entries={entries} currentUserId={currentUserId} />
    </>
  )
}
