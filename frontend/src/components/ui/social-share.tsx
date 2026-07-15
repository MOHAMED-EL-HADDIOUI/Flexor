"use client"

import { Share2, Twitter, Linkedin, Link2 } from "lucide-react"
import { cn } from "@/lib/utils"

interface SocialShareProps {
  score: number
  level: string
  className?: string
}

export function SocialShare({ score, level, className }: SocialShareProps) {
  const text = `My Flexor Cognitive Fitness Score is ${score}! 🧠 I'm a ${level}. Train your brain before AI thinks for you.`

  const shareTwitter = () => {
    window.open(
      `https://twitter.com/intent/tweet?text=${encodeURIComponent(text)}`,
      "_blank"
    )
  }

  const shareLinkedIn = () => {
    window.open(
      `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent("https://flexor.ai")}&summary=${encodeURIComponent(text)}`,
      "_blank"
    )
  }

  const copyLink = () => {
    navigator.clipboard.writeText(text)
  }

  return (
    <div className={cn("flex items-center gap-2", className)}>
      <button
        onClick={shareTwitter}
        className="p-2 hover:bg-white/10 rounded-lg transition-colors"
        title="Share on Twitter"
      >
        <Twitter className="w-5 h-5" />
      </button>
      <button
        onClick={shareLinkedIn}
        className="p-2 hover:bg-white/10 rounded-lg transition-colors"
        title="Share on LinkedIn"
      >
        <Linkedin className="w-5 h-5" />
      </button>
      <button
        onClick={copyLink}
        className="p-2 hover:bg-white/10 rounded-lg transition-colors"
        title="Copy to clipboard"
      >
        <Link2 className="w-5 h-5" />
      </button>
    </div>
  )
}
