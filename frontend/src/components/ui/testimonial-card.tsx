"use client"

import { motion } from "framer-motion"
import { Star } from "lucide-react"
import { cn } from "@/lib/utils"

interface TestimonialCardProps {
  name: string
  role: string
  content: string
  score: number
  index?: number
  className?: string
}

export function TestimonialCard({ name, role, content, score, index = 0, className }: TestimonialCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, delay: index * 0.1 }}
      viewport={{ once: true }}
      className={cn("glass-card p-6", className)}
    >
      <div className="flex items-center gap-1 mb-4">
        {[...Array(5)].map((_, j) => (
          <Star key={j} className="w-4 h-4 fill-purple-400 text-purple-400" />
        ))}
      </div>
      <p className="text-sm text-muted-foreground mb-4">&quot;{content}&quot;</p>
      <div className="flex items-center justify-between">
        <div>
          <div className="font-medium text-sm">{name}</div>
          <div className="text-xs text-muted-foreground">{role}</div>
        </div>
        <div className="text-right">
          <div className="text-lg font-bold gradient-text">{score}</div>
          <div className="text-xs text-muted-foreground">Score</div>
        </div>
      </div>
    </motion.div>
  )
}
