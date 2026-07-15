"use client"

import { cn } from "@/lib/utils"

interface SubmitButtonProps {
  loading?: boolean
  disabled?: boolean
  onClick?: () => void
  className?: string
}

export function SubmitButton({ loading, disabled, onClick, className }: SubmitButtonProps) {
  return (
    <button
      onClick={onClick}
      disabled={disabled || loading}
      className={cn(
        "px-6 py-2 bg-purple-600 hover:bg-purple-700 text-white rounded-lg font-medium transition-colors disabled:opacity-50 disabled:cursor-not-allowed",
        className
      )}
    >
      {loading ? "Evaluating..." : "Submit Answer"}
    </button>
  )
}
