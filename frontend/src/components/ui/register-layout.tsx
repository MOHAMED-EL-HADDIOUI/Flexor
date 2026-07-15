"use client"

import { AuthForm } from "./auth-form"

interface RegisterLayoutProps {
  onSubmit: (data: { email: string; name?: string; password: string }) => Promise<void>
  error?: string
  loading?: boolean
}

export function RegisterLayout({ onSubmit, error, loading }: RegisterLayoutProps) {
  return (
    <AuthForm
      type="register"
      onSubmit={onSubmit}
      error={error}
      loading={loading}
    />
  )
}
