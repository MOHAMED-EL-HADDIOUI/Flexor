"use client"

import { useRouter } from "next/navigation"
import { useEffect } from "react"
import { useAuthStore } from "@/stores/auth"

/**
 * Redirects to /login if user is not authenticated.
 * Call this at the top of any protected page.
 */
export function useAuthGuard() {
  const router = useRouter()
  const { isAuthenticated } = useAuthStore()

  useEffect(() => {
    if (typeof window !== "undefined" && !isAuthenticated) {
      const token = localStorage.getItem("token")
      if (!token) {
        router.push("/login")
      }
    }
  }, [isAuthenticated, router])

  return isAuthenticated
}
