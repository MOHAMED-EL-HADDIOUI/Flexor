"use client"

import { AdminStats } from "./admin-stats"
import { UsersTable } from "./users-table"
import { PageHeader } from "./page-header"
import { Settings } from "lucide-react"

interface User {
  id: string
  name: string
  email: string
  level: string
  score: number
}

interface AdminLayoutFullProps {
  analytics: {
    total_users: number
    total_challenges: number
    total_attempts: number
    average_score: number
  }
  users: User[]
}

export function AdminLayoutFull({ analytics, users }: AdminLayoutFullProps) {
  return (
    <>
      <PageHeader title="Admin Dashboard" icon={Settings} />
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
