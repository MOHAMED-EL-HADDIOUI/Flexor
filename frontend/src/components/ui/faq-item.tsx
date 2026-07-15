"use client"

import { useState } from "react"
import { ChevronDown } from "lucide-react"
import { cn } from "@/lib/utils"

interface FAQItemProps {
  question: string
  answer: string
  className?: string
}

export function FAQItem({ question, answer, className }: FAQItemProps) {
  const [open, setOpen] = useState(false)

  return (
    <div className={cn("glass-card", className)}>
      <button
        onClick={() => setOpen(!open)}
        className="w-full p-6 flex items-center justify-between text-left"
      >
        <span className="font-semibold">{question}</span>
        <ChevronDown
          className={cn(
            "w-5 h-5 text-muted-foreground transition-transform",
            open && "rotate-180"
          )}
        />
      </button>
      {open && (
        <div className="px-6 pb-6">
          <p className="text-sm text-muted-foreground">{answer}</p>
        </div>
      )}
    </div>
  )
}
