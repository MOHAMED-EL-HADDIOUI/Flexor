"use client"

import { AdminStats } from "./admin-stats"
import { UsersTable } from "./users-table"

interface User {
  id: string
  name: string
  email: string
  level: string
  score: number
}

interface AdminLayoutProps {
  analytics: {
    total_users: number
    total_challenges: number
    total_attempts: number
    average_score: number
  }
  users: User[]
}

export function AdminLayout({ analytics, users }: AdminLayoutProps) {
  return (
    <>
      <AdminStats
        totalUsers={analytics.total_users}
        totalChallenges={analytics.total_challenges}
        totalAttempts={analytics.total_attempts}
        avgScore={analytics.average_score}
      />

      <UsersTable users={users} />
    </>
  )
}
