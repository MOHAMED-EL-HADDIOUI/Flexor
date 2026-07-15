"use client"

import { cn } from "@/lib/utils"

interface ChallengeContentProps {
  title: string
  description: string
  category: string
  difficulty: string
  prompt: string
  className?: string
}

const categoryColors: Record<string, string> = {
  writing: "bg-purple-500/20 text-purple-400",
  coding: "bg-blue-500/20 text-blue-400",
  critical_thinking: "bg-amber-500/20 text-amber-400",
  decision: "bg-emerald-500/20 text-emerald-400",
  memory: "bg-pink-500/20 text-pink-400",
  math: "bg-cyan-500/20 text-cyan-400",
  communication: "bg-indigo-500/20 text-indigo-400",
  bug_fixing: "bg-red-500/20 text-red-400",
  system_design: "bg-violet-500/20 text-violet-400",
  product_design: "bg-teal-500/20 text-teal-400",
  interview: "bg-orange-500/20 text-orange-400",
  presentation: "bg-rose-500/20 text-rose-400",
}

const difficultyColors: Record<string, string> = {
  easy: "bg-emerald-500/20 text-emerald-400",
  medium: "bg-blue-500/20 text-blue-400",
  hard: "bg-orange-500/20 text-orange-400",
  expert: "bg-red-500/20 text-red-400",
}

export function ChallengeContent({
  title,
  description,
  category,
  difficulty,
  prompt,
  className,
}: ChallengeContentProps) {
  return (
    <div className={cn("mb-6", className)}>
      <div className="flex items-center gap-2 mb-2">
        <span className={cn("px-2 py-0.5 rounded text-xs font-medium", categoryColors[category] || "bg-gray-500/20 text-gray-400")}>
          {category.replace("_", " ")}
        </span>
        <span className={cn("px-2 py-0.5 rounded text-xs font-medium", difficultyColors[difficulty] || "")}>
          {difficulty}
        </span>
      </div>
      <h1 className="text-2xl font-bold mb-2">{title}</h1>
      <p className="text-muted-foreground mb-4">{description}</p>
      <div className="glass-card p-6">
        <h3 className="font-semibold mb-3">Challenge</h3>
        <div className="bg-black/20 rounded-lg p-4 text-sm whitespace-pre-wrap font-mono">
          {prompt}
        </div>
      </div>
    </div>
  )
}
