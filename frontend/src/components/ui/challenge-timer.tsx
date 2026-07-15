"use client"

import { useEffect, useState, useRef } from "react"
import { motion } from "framer-motion"
import { Clock, AlertTriangle } from "lucide-react"
import { cn } from "@/lib/utils"

interface ChallengeTimerProps {
  totalSeconds: number
  onTimeUp?: () => void
  onTick?: (remaining: number) => void
  className?: string
}

export function ChallengeTimer({ totalSeconds, onTimeUp, onTick, className }: ChallengeTimerProps) {
  const [seconds, setSeconds] = useState(totalSeconds)
  const intervalRef = useRef<NodeJS.Timeout | null>(null)

  useEffect(() => {
    intervalRef.current = setInterval(() => {
      setSeconds((prev) => {
        if (prev <= 1) {
          if (intervalRef.current) clearInterval(intervalRef.current)
          onTimeUp?.()
          return 0
        }
        onTick?.(prev - 1)
        return prev - 1
      })
    }, 1000)

    return () => {
      if (intervalRef.current) clearInterval(intervalRef.current)
    }
  }, [])

  const minutes = Math.floor(seconds / 60)
  const secs = seconds % 60

  const getColor = () => {
    if (seconds < 60) return "text-red-400"
    if (seconds < 120) return "text-yellow-400"
    return "text-foreground"
  }

  return (
    <div className={cn("flex items-center gap-2", className)}>
      <Clock className={cn("w-5 h-5", getColor())} />
      <span className={cn("text-lg font-mono font-bold", getColor())}>
        {minutes}:{String(secs).padStart(2, "0")}
      </span>
      {seconds < 60 && seconds > 0 && (
        <motion.div
          animate={{ opacity: [1, 0.5, 1] }}
          transition={{ repeat: Infinity, duration: 1 }}
          className="w-2 h-2 rounded-full bg-red-400"
        />
      )}
      {seconds === 0 && (
        <div className="flex items-center gap-1 text-red-400 text-sm">
          <AlertTriangle className="w-4 h-4" />
          Time&apos;s up!
        </div>
      )}
    </div>
  )
}
