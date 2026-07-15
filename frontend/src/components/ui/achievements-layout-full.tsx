"use client"

import { AchievementGallery } from "./achievement-gallery"
import { PageHeader } from "./page-header"
import { Award } from "lucide-react"
import type { Achievement, AchievementDefinition } from "@/lib/types"

interface AchievementsLayoutFullProps {
  unlocked: Achievement[]
  available: AchievementDefinition[]
}

export function AchievementsLayoutFull({ unlocked, available }: AchievementsLayoutFullProps) {
  return (
    <>
      <PageHeader
        title="Achievements"
        description={`${unlocked.length} unlocked • ${available.length} remaining`}
        icon={Award}
      />
      <AchievementGallery unlocked={unlocked} available={available} />
    </>
  )
}
