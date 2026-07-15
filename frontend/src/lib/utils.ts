import { type ClassValue, clsx } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

export function formatScore(score: number): string {
  return score.toFixed(1)
}

export function getScoreColor(score: number): string {
  if (score >= 80) return "text-emerald-400"
  if (score >= 60) return "text-blue-400"
  if (score >= 40) return "text-yellow-400"
  return "text-red-400"
}

export function getLevelLabel(level: string): string {
  const labels: Record<string, string> = {
    beginner: "Beginner",
    explorer: "Explorer",
    thinker: "Thinker",
    strategist: "Strategist",
    mastermind: "Mastermind",
  }
  return labels[level] || level
}

export function getLevelColor(level: string): string {
  const colors: Record<string, string> = {
    beginner: "text-gray-400",
    explorer: "text-blue-400",
    thinker: "text-purple-400",
    strategist: "text-amber-400",
    mastermind: "text-rose-400",
  }
  return colors[level] || "text-gray-400"
}
