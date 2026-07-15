"use client"

import { cn } from "@/lib/utils"

interface AIFeedbackProps {
  feedback: string
  className?: string
}

export function AIFeedback({ feedback, className }: AIFeedbackProps) {
  return (
    <div className={cn("glass-card p-6", className)}>
      <h3 className="font-semibold mb-3">AI Feedback</h3>
      <p className="text-sm text-muted-foreground leading-relaxed">{feedback}</p>
    </div>
  )
}
