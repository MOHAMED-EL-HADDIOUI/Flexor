"use client"

import { useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { useAuthStore } from "@/stores/auth"
import { LoginLayout } from "@/components/ui/login-layout"
import type { User } from "@/lib/types"

export default function LoginPage() {
  const router = useRouter()
  const { setAuth } = useAuthStore()
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (data: { email: string; password: string }) => {
    setError("")
    setLoading(true)
    try {
      const tokenData = await api.auth.login(data)
      localStorage.setItem("token", tokenData.access_token)
      const user: User = await api.auth.me()
      setAuth(user, tokenData.access_token)
      router.push("/dashboard")
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : "Login failed"
      setError(msg)
    } finally {
      setLoading(false)
    }
  }

  return <LoginLayout onSubmit={handleSubmit} error={error} loading={loading} />
}
