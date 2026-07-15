"use client"

import { motion } from "framer-motion"
import { Zap } from "lucide-react"

interface ChallengeStartProps {
  timeLimit: number
  onStart: () => void
}

export function ChallengeStart({ timeLimit, onStart }: ChallengeStartProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="text-center"
    >
      <button
        onClick={onStart}
        className="px-8 py-3 bg-purple-600 hover:bg-purple-700 text-white rounded-xl font-medium transition-all hover:shadow-[0_0_20px_rgba(168,85,247,0.4)]"
      >
        Start Challenge
      </button>
      <p className="text-sm text-muted-foreground mt-3">
        You&apos;ll have {Math.floor(timeLimit / 60)} minutes to complete this challenge
      </p>
    </motion.div>
  )
}
