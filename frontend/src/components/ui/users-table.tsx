"use client"

import { AdminTable } from "./admin-table"

interface User {
  id: string
  name: string
  email: string
  level: string
  score: number
}

interface UsersTableProps {
  users: User[]
}

export function UsersTable({ users }: UsersTableProps) {
  const columns = [
    { key: "name", label: "Name" },
    { key: "email", label: "Email" },
    { key: "level", label: "Level", render: (user: User) => <span className="capitalize">{user.level}</span> },
    { key: "score", label: "Score", render: (user: User) => <span className="font-medium">{user.score?.toFixed(1)}</span> },
  ]

  return (
    <div className="glass-card p-6">
      <h2 className="font-semibold mb-4">Users</h2>
      <AdminTable columns={columns} data={users} />
    </div>
  )
}
