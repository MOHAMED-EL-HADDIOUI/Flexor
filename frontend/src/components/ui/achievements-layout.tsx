"use client"

import { AchievementGallery } from "./achievement-gallery"
import { EmptyState } from "./empty-state"
import { Award } from "lucide-react"
import type { Achievement, AchievementDefinition } from "@/lib/types"

interface AchievementsLayoutProps {
  unlocked: Achievement[]
  available: AchievementDefinition[]
}

export function AchievementsLayout({ unlocked, available }: AchievementsLayoutProps) {
  return (
    <>
      <div className="mb-8">
        <h1 className="text-3xl font-bold mb-2">Achievements</h1>
        <p className="text-muted-foreground">
          {unlocked.length} unlocked • {available.length} remaining
        </p>
      </div>

      {unlocked.length === 0 && available.length === 0 ? (
        <EmptyState
          icon={Award}
          title="No achievements yet"
          description="Complete challenges to unlock achievements!"
        />
      ) : (
        <AchievementGallery unlocked={unlocked} available={available} />
      )}
    </>
  )
}
