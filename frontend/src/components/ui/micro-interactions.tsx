"use client"

import { motion, useMotionValue, useTransform, useSpring } from "framer-motion"
import { useEffect, useState } from "react"
import { cn } from "@/lib/utils"

// ─── Animated Counter ────────────────────────────────────

export function AnimatedCounter({
  value,
  duration = 1,
  className,
}: {
  value: number
  duration?: number
  className?: string
}) {
  const [displayValue, setDisplayValue] = useState(0)

  useEffect(() => {
    let start = 0
    const end = value
    const increment = end / (duration * 60)
    const timer = setInterval(() => {
      start += increment
      if (start >= end) {
        setDisplayValue(end)
        clearInterval(timer)
      } else {
        setDisplayValue(Math.floor(start))
      }
    }, 1000 / 60)

    return () => clearInterval(timer)
  }, [value, duration])

  return (
    <span className={cn("stat-value", className)}>
      {displayValue.toLocaleString()}
    </span>
  )
}

// ─── Progress Ring ───────────────────────────────────────

export function ProgressRing({
  value,
  size = 80,
  strokeWidth = 6,
  className,
}: {
  value: number
  size?: number
  strokeWidth?: number
  className?: string
}) {
  const radius = (size - strokeWidth) / 2
  const circumference = radius * 2 * Math.PI
  const offset = circumference - (value / 100) * circumference

  return (
    <div className={cn("relative inline-flex items-center justify-center", className)}>
      <svg width={size} height={size} className="-rotate-90">
        {/* Background circle */}
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          fill="none"
          stroke="rgba(255,255,255,0.1)"
          strokeWidth={strokeWidth}
        />
        {/* Progress circle */}
        <motion.circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          fill="none"
          stroke="url(#progressGradient)"
          strokeWidth={strokeWidth}
          strokeLinecap="round"
          strokeDasharray={circumference}
          initial={{ strokeDashoffset: circumference }}
          animate={{ strokeDashoffset: offset }}
          transition={{ duration: 1.5, ease: "easeOut" }}
        />
        <defs>
          <linearGradient id="progressGradient" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stopColor="#8b5cf6" />
            <stop offset="50%" stopColor="#3b82f6" />
            <stop offset="100%" stopColor="#06b6d4" />
          </linearGradient>
        </defs>
      </svg>
      <div className="absolute inset-0 flex items-center justify-center">
        <span className="text-lg font-bold">{Math.round(value)}%</span>
      </div>
    </div>
  )
}

// ─── Glow Button ─────────────────────────────────────────

export function GlowButton({
  children,
  onClick,
  className,
  disabled,
}: {
  children: React.ReactNode
  onClick?: () => void
  className?: string
  disabled?: boolean
}) {
  return (
    <motion.button
      onClick={onClick}
      disabled={disabled}
      whileHover={{ scale: disabled ? 1 : 1.02 }}
      whileTap={{ scale: disabled ? 1 : 0.98 }}
      className={cn(
        "relative px-6 py-3 rounded-xl font-semibold text-white overflow-hidden",
        "bg-gradient-to-r from-purple-600 to-blue-600",
        "shadow-lg shadow-purple-500/25",
        "hover:shadow-xl hover:shadow-purple-500/30",
        "disabled:opacity-50 disabled:cursor-not-allowed",
        "transition-shadow duration-300",
        className
      )}
    >
      <span className="relative z-10">{children}</span>
      <div className="absolute inset-0 bg-gradient-to-r from-purple-500 to-blue-500 opacity-0 hover:opacity-100 transition-opacity" />
    </motion.button>
  )
}

// ─── Tilt Card ───────────────────────────────────────────

export function TiltCard({
  children,
  className,
}: {
  children: React.ReactNode
  className?: string
}) {
  const x = useMotionValue(0)
  const y = useMotionValue(0)

  const rotateX = useSpring(useTransform(y, [-0.5, 0.5], [5, -5]), {
    stiffness: 300,
    damping: 30,
  })
  const rotateY = useSpring(useTransform(x, [-0.5, 0.5], [-5, 5]), {
    stiffness: 300,
    damping: 30,
  })

  const handleMouseMove = (e: React.MouseEvent<HTMLDivElement>) => {
    const rect = e.currentTarget.getBoundingClientRect()
    const centerX = rect.left + rect.width / 2
    const centerY = rect.top + rect.height / 2
    x.set((e.clientX - centerX) / rect.width)
    y.set((e.clientY - centerY) / rect.height)
  }

  const handleMouseLeave = () => {
    x.set(0)
    y.set(0)
  }

  return (
    <motion.div
      onMouseMove={handleMouseMove}
      onMouseLeave={handleMouseLeave}
      style={{ rotateX, rotateY, perspective: 1000 }}
      className={cn("transform-gpu", className)}
    >
      {children}
    </motion.div>
  )
}

// ─── Hover Scale ─────────────────────────────────────────

export function HoverScale({
  children,
  scale = 1.02,
  className,
}: {
  children: React.ReactNode
  scale?: number
  className?: string
}) {
  return (
    <motion.div
      whileHover={{ scale }}
      whileTap={{ scale: 0.98 }}
      transition={{ type: "spring", stiffness: 400, damping: 17 }}
      className={className}
    >
      {children}
    </motion.div>
  )
}

// ─── Confetti Burst ──────────────────────────────────────

export function ConfettiBurst({ trigger }: { trigger: boolean }) {
  if (!trigger) return null

  return (
    <div className="fixed inset-0 pointer-events-none z-50">
      {Array.from({ length: 50 }).map((_, i) => (
        <motion.div
          key={i}
          className="absolute w-2 h-2 rounded-full"
          style={{
            left: `${Math.random() * 100}%`,
            top: `${Math.random() * 100}%`,
            backgroundColor: ["#8b5cf6", "#3b82f6", "#06b6d4", "#22c55e", "#f59e0b"][i % 5],
          }}
          initial={{ opacity: 1, scale: 0 }}
          animate={{
            opacity: [1, 1, 0],
            scale: [0, 1, 0],
            x: (Math.random() - 0.5) * 200,
            y: (Math.random() - 0.5) * 200,
          }}
          transition={{
            duration: 1 + Math.random() * 0.5,
            ease: "easeOut",
          }}
        />
      ))}
    </div>
  )
}

// ─── Typewriter Effect ───────────────────────────────────

export function Typewriter({
  text,
  speed = 50,
  className,
  onComplete,
}: {
  text: string
  speed?: number
  className?: string
  onComplete?: () => void
}) {
  const [displayText, setDisplayText] = useState("")
  const [index, setIndex] = useState(0)

  useEffect(() => {
    if (index < text.length) {
      const timer = setTimeout(() => {
        setDisplayText((prev) => prev + text[index])
        setIndex((prev) => prev + 1)
      }, speed)
      return () => clearTimeout(timer)
    } else if (onComplete) {
      onComplete()
    }
  }, [index, text, speed, onComplete])

  return (
    <span className={className}>
      {displayText}
      {index < text.length && (
        <span className="animate-pulse text-purple-400">|</span>
      )}
    </span>
  )
}

// ─── Pulse Dot ───────────────────────────────────────────

export function PulseDot({ color = "bg-purple-400" }: { color?: string }) {
  return (
    <span className="relative flex h-2 w-2">
      <span className={cn("animate-ping absolute inline-flex h-full w-full rounded-full opacity-75", color)} />
      <span className={cn("relative inline-flex rounded-full h-2 w-2", color)} />
    </span>
  )
}

// ─── Gradient Orb ────────────────────────────────────────

export function GradientOrb({
  className,
  size = 300,
}: {
  className?: string
  size?: number
}) {
  return (
    <div
      className={cn("absolute rounded-full blur-3xl opacity-20 pointer-events-none", className)}
      style={{
        width: size,
        height: size,
        background: "radial-gradient(circle, rgba(139, 92, 246, 0.5) 0%, transparent 70%)",
      }}
    />
  )
}
