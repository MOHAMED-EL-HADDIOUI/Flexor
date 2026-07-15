"use client"

import { AuthForm } from "./auth-form"

interface LoginLayoutProps {
  onSubmit: (data: { email: string; password: string }) => Promise<void>
  error?: string
  loading?: boolean
}

export function LoginLayout({ onSubmit, error, loading }: LoginLayoutProps) {
  return (
    <AuthForm
      type="login"
      onSubmit={onSubmit}
      error={error}
      loading={loading}
    />
  )
}
