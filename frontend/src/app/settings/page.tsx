"use client"

import { useRouter } from "next/navigation"
import { useAuthStore } from "@/stores/auth"
import { SettingsLayoutFull } from "@/components/ui/settings-layout-full"

export default function SettingsPage() {
  const router = useRouter()
  const { user, logout } = useAuthStore()

  const handleLogout = () => {
    logout()
    router.push("/")
  }

  return (
    <SettingsLayoutFull
      userName={user?.name || "User"}
      userEmail={user?.email || "user@example.com"}
      onLogout={handleLogout}
    />
  )
}
