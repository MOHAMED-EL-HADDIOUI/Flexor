"use client"

import Link from "next/link"
import { Clock, ArrowRight, Sparkles } from "lucide-react"
import { cn } from "@/lib/utils"
import type { ChallengeCategory, Difficulty } from "@/lib/types"

interface ChallengeCardProps {
  id: string
  title: string
  description: string
  category: string
  difficulty: string
  timeLimit: number
  className?: string
}

const difficultyConfig: Record<Difficulty, { bg: string; text: string; glow: string }> = {
  easy: { bg: "bg-emerald-500/20", text: "text-emerald-400", glow: "shadow-emerald-500/20" },
  medium: { bg: "bg-blue-500/20", text: "text-blue-400", glow: "shadow-blue-500/20" },
  hard: { bg: "bg-orange-500/20", text: "text-orange-400", glow: "shadow-orange-500/20" },
  expert: { bg: "bg-red-500/20", text: "text-red-400", glow: "shadow-red-500/20" },
}

const categoryConfig: Record<string, { bg: string; text: string; icon: string }> = {
  writing: { bg: "bg-purple-500/20", text: "text-purple-400", icon: "✍️" },
  coding: { bg: "bg-blue-500/20", text: "text-blue-400", icon: "💻" },
  critical_thinking: { bg: "bg-amber-500/20", text: "text-amber-400", icon: "🧠" },
  decision: { bg: "bg-emerald-500/20", text: "text-emerald-400", icon: "🎯" },
  memory: { bg: "bg-pink-500/20", text: "text-pink-400", icon: "🧩" },
  math: { bg: "bg-cyan-500/20", text: "text-cyan-400", icon: "🔢" },
  communication: { bg: "bg-indigo-500/20", text: "text-indigo-400", icon: "💬" },
  bug_fixing: { bg: "bg-red-500/20", text: "text-red-400", icon: "🐛" },
  system_design: { bg: "bg-violet-500/20", text: "text-violet-400", icon: "🏗️" },
  product_design: { bg: "bg-teal-500/20", text: "text-teal-400", icon: "🎨" },
  interview: { bg: "bg-orange-500/20", text: "text-orange-400", icon: "🤝" },
  presentation: { bg: "bg-rose-500/20", text: "text-rose-400", icon: "🎤" },
}

export function ChallengeCard({
  id,
  title,
  description,
  category,
  difficulty,
  timeLimit,
  className,
}: ChallengeCardProps) {
  const diff = difficultyConfig[difficulty as Difficulty] || difficultyConfig.easy
  const cat = categoryConfig[category as ChallengeCategory] || { bg: "bg-gray-500/20", text: "text-gray-400", icon: "📝" }

  return (
    <Link href={`/challenges/${id}`}>
      <div className={cn("card-3d group cursor-pointer h-full", className)}>
        <div className={cn("card-3d-inner p-6 h-full flex flex-col", "bg-gradient-to-br", cat.bg)}>
          {/* Header */}
          <div className="flex items-center gap-2 mb-4">
            <span className={cn("px-3 py-1 rounded-full text-xs font-medium border border-white/10", cat.bg, cat.text)}>
              <span className="mr-1">{cat.icon}</span>
              {category.replace("_", " ")}
            </span>
            <span className={cn("px-3 py-1 rounded-full text-xs font-medium border border-white/10", diff.bg, diff.text)}>
              {difficulty}
            </span>
          </div>

          {/* Content */}
          <h3 className="font-semibold text-lg mb-2 group-hover:text-white transition-colors">
            {title}
          </h3>
          <p className="text-sm text-muted-foreground mb-4 line-clamp-2 flex-1">
            {description}
          </p>

          {/* Footer */}
          <div className="flex items-center justify-between pt-4 border-t border-white/10">
            <div className="flex items-center gap-2 text-sm text-muted-foreground">
              <Clock className="w-4 h-4" />
              <span>{Math.floor(timeLimit / 60)}:{String(timeLimit % 60).padStart(2, "0")}</span>
            </div>
            <div className="flex items-center gap-2 text-sm font-medium text-purple-400 group-hover:text-purple-300 transition-colors">
              <span>Start</span>
              <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
            </div>
          </div>
        </div>
      </div>
    </Link>
  )
}
