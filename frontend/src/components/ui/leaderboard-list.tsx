"use client"

import { LeaderboardRow } from "./leaderboard-row"
import { EmptyState } from "./empty-state"
import { Trophy } from "lucide-react"
import type { LeaderboardEntry } from "@/lib/types"

interface LeaderboardListProps {
  entries: LeaderboardEntry[]
  currentUserId?: string
}

export function LeaderboardList({ entries, currentUserId }: LeaderboardListProps) {
  if (!entries.length) {
    return (
      <EmptyState
        icon={Trophy}
        title="No entries yet"
        description="Be the first to appear on the leaderboard!"
      />
    )
  }

  return (
    <div className="space-y-2">
      {entries.map((entry) => (
        <LeaderboardRow
          key={entry.user_id}
          rank={entry.rank}
          name={entry.user_name}
          avatar={entry.user_avatar}
          score={entry.score}
          level={entry.level}
          isCurrentUser={entry.user_id === currentUserId}
        />
      ))}
    </div>
  )
}
