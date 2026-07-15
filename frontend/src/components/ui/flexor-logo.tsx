"use client"

import { Brain } from "lucide-react"
import { cn } from "@/lib/utils"

interface FlexorLogoProps {
  size?: "sm" | "md" | "lg" | "xl"
  showText?: boolean
  showTagline?: boolean
  className?: string
  animated?: boolean
}

const sizeConfig = {
  sm: {
    icon: "w-5 h-5",
    container: "w-8 h-8",
    text: "text-sm",
    tagline: "text-[10px]",
  },
  md: {
    icon: "w-5 h-5",
    container: "w-10 h-10",
    text: "text-base",
    tagline: "text-xs",
  },
  lg: {
    icon: "w-6 h-6",
    container: "w-12 h-12",
    text: "text-lg",
    tagline: "text-sm",
  },
  xl: {
    icon: "w-8 h-8",
    container: "w-16 h-16",
    text: "text-2xl",
    tagline: "text-sm",
  },
}

export function FlexorLogo({
  size = "md",
  showText = true,
  showTagline = false,
  className,
  animated = false,
}: FlexorLogoProps) {
  const config = sizeConfig[size]

  return (
    <div className={cn("flex items-center gap-3", className)}>
      {/* Icon */}
      <div className="relative">
        <div
          className={cn(
            config.container,
            "rounded-xl bg-gradient-to-br from-purple-500 to-blue-500 flex items-center justify-center",
            "shadow-lg shadow-purple-500/25",
            animated && "hover:shadow-purple-500/40 transition-shadow"
          )}
        >
          <Brain className={cn(config.icon, "text-white")} />
        </div>
        {animated && (
          <div className="absolute -top-1 -right-1 w-3 h-3 bg-cyan-400 rounded-full animate-pulse" />
        )}
      </div>

      {/* Text */}
      {showText && (
        <div>
          <span className={cn("font-bold", config.text)}>Flexor</span>
          {showTagline && (
            <div className={cn(config.tagline, "text-muted-foreground")}>
              Train your brain
            </div>
          )}
        </div>
      )}
    </div>
  )
}

// ─── Standalone Logo for Hero/Landing ────────────────────

export function FlexorLogoHero({ className }: { className?: string }) {
  return (
    <div className={cn("flex flex-col items-center gap-4", className)}>
      <div className="relative">
        <div className="w-20 h-20 rounded-2xl bg-gradient-to-br from-purple-500 to-blue-500 flex items-center justify-center shadow-2xl shadow-purple-500/30">
          <Brain className="w-10 h-10 text-white" />
        </div>
        <div className="absolute -top-2 -right-2 w-6 h-6 bg-cyan-400 rounded-full animate-pulse shadow-lg shadow-cyan-400/50" />
        <div className="absolute -bottom-1 -left-1 w-4 h-4 bg-purple-400 rounded-full animate-pulse shadow-lg shadow-purple-400/50" style={{ animationDelay: "0.5s" }} />
      </div>
    </div>
  )
}

// ─── Inline Logo for Text Context ────────────────────────

export function FlexorLogoInline({ className }: { className?: string }) {
  return (
    <span className={cn("inline-flex items-center gap-1.5 font-bold", className)}>
      <Brain className="w-4 h-4 text-purple-400" />
      Flexor
    </span>
  )
}
