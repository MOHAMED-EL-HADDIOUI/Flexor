"use client"

import { useEffect, useState } from "react"
import { Bell } from "lucide-react"
import { cn } from "@/lib/utils"
import { api } from "@/lib/api"
import type { Notification } from "@/lib/types"

interface NotificationBellProps {
  className?: string
}

export function NotificationBell({ className }: NotificationBellProps) {
  const [count, setCount] = useState(0)

  useEffect(() => {
    const load = async () => {
      try {
        const notifications: Notification[] = await api.notifications.list()
        const unread = notifications.filter((n) => !n.read).length
        setCount(unread)
      } catch (e) {
        // Silently fail
      }
    }
    load()
  }, [])

  return (
    <button className={cn("relative p-2 hover:bg-white/10 rounded-lg transition-colors", className)}>
      <Bell className="w-5 h-5" />
      {count > 0 && (
        <span className="absolute -top-1 -right-1 w-5 h-5 bg-red-500 text-white text-xs rounded-full flex items-center justify-center">
          {count > 9 ? "9+" : count}
        </span>
      )}
    </button>
  )
}
