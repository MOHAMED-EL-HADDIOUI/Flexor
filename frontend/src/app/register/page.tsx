"use client"

import { useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { useAuthStore } from "@/stores/auth"
import { RegisterLayout } from "@/components/ui/register-layout"
import type { User } from "@/lib/types"

export default function RegisterPage() {
  const router = useRouter()
  const { setAuth } = useAuthStore()
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (data: { email: string; name?: string; password: string }) => {
    setError("")
    setLoading(true)
    try {
      const tokenData = await api.auth.register({
        email: data.email,
        name: data.name || "",
        password: data.password,
      })
      localStorage.setItem("token", tokenData.access_token)
      const user: User = await api.auth.me()
      setAuth(user, tokenData.access_token)
      router.push("/dashboard")
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : "Registration failed"
      setError(msg)
    } finally {
      setLoading(false)
    }
  }

  return <RegisterLayout onSubmit={handleSubmit} error={error} loading={loading} />
}
