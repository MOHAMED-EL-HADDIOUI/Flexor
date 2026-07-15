import { cn } from "@/lib/utils"

interface GlassCardProps {
  children: React.ReactNode
  glow?: boolean
  className?: string
}

export function GlassCard({ children, glow = false, className }: GlassCardProps) {
  return (
    <div className={cn("glass-card", glow && "glow-border", className)}>
      {children}
    </div>
  )
}
