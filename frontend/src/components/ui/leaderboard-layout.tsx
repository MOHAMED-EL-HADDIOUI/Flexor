"use client"

import { UserRank } from "./user-rank"
import { LeaderboardList } from "./leaderboard-list"
import { PeriodTabs } from "./period-tabs"
import { Trophy } from "lucide-react"
import type { LeaderboardEntry } from "@/lib/types"

interface LeaderboardLayoutProps {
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

export function LeaderboardLayout({
  period,
  entries,
  userRank,
  currentUserId,
  onPeriodChange,
}: LeaderboardLayoutProps) {
  return (
    <>
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-bold">Leaderboard</h1>
          <p className="text-muted-foreground">Top thinkers this {period.replace("_", " ")}</p>
        </div>
        <Trophy className="w-10 h-10 text-purple-400" />
      </div>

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
