"use client"

import { useEffect, useState } from "react"
import { motion } from "framer-motion"
import { Clock } from "lucide-react"
import { cn } from "@/lib/utils"

interface TimerProps {
  initialSeconds: number
  onTimeUp?: () => void
  className?: string
}

export function Timer({ initialSeconds, onTimeUp, className }: TimerProps) {
  const [seconds, setSeconds] = useState(initialSeconds)

  useEffect(() => {
    if (seconds <= 0) {
      onTimeUp?.()
      return
    }

    const interval = setInterval(() => {
      setSeconds((prev) => {
        if (prev <= 1) {
          clearInterval(interval)
          return 0
        }
        return prev - 1
      })
    }, 1000)

    return () => clearInterval(interval)
  }, [])

  const minutes = Math.floor(seconds / 60)
  const secs = seconds % 60

  const getColor = () => {
    if (seconds < 60) return "text-red-400"
    if (seconds < 120) return "text-yellow-400"
    return "text-foreground"
  }

  return (
    <div className={cn("flex items-center gap-2 font-mono", getColor(), className)}>
      <Clock className="w-5 h-5" />
      <span className="text-xl font-bold">
        {minutes}:{String(secs).padStart(2, "0")}
      </span>
      {seconds < 60 && seconds > 0 && (
        <motion.div
          animate={{ opacity: [1, 0.5, 1] }}
          transition={{ repeat: Infinity, duration: 1 }}
          className="w-2 h-2 rounded-full bg-red-400"
        />
      )}
    </div>
  )
}
