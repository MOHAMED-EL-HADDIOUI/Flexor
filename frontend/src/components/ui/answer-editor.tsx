"use client"

import { useState } from "react"
import { cn } from "@/lib/utils"

interface AnswerEditorProps {
  value: string
  onChange: (value: string) => void
  disabled?: boolean
  placeholder?: string
  className?: string
}

export function AnswerEditor({
  value,
  onChange,
  disabled = false,
  placeholder = "Type your answer here...",
  className,
}: AnswerEditorProps) {
  const [focused, setFocused] = useState(false)

  return (
    <div className={cn("space-y-2", className)}>
      <div
        className={cn(
          "relative rounded-xl border transition-all",
          focused ? "ring-2 ring-purple-500/50 border-purple-500/30" : "border-white/10",
          disabled && "opacity-50 cursor-not-allowed"
        )}
      >
        <textarea
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onFocus={() => setFocused(true)}
          onBlur={() => setFocused(false)}
          disabled={disabled}
          placeholder={placeholder}
          className="w-full h-48 p-4 bg-white/5 rounded-xl text-foreground placeholder:text-muted-foreground focus:outline-none resize-none font-mono text-sm"
        />
      </div>
      <div className="flex items-center justify-between text-sm text-muted-foreground">
        <span>{value.length} characters</span>
        <span>{value.split(/\s+/).filter(Boolean).length} words</span>
      </div>
    </div>
  )
}
