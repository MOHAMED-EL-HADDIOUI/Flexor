"use client"

import { AchievementCard } from "./achievement-card"
import type { Achievement, AchievementDefinition } from "@/lib/types"

interface AchievementGalleryProps {
  unlocked: Achievement[]
  available: AchievementDefinition[]
}

export function AchievementGallery({ unlocked, available }: AchievementGalleryProps) {
  return (
    <>
      {unlocked.length > 0 && (
        <div className="mb-12">
          <h2 className="text-xl font-semibold mb-4">Unlocked</h2>
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
            {unlocked.map((ach) => (
              <AchievementCard
                key={ach.id}
                title={ach.title}
                description={ach.description}
                icon={ach.icon_url || "🏆"}
                unlocked={true}
                unlockedAt={ach.unlocked_at || undefined}
              />
            ))}
          </div>
        </div>
      )}

      {available.length > 0 && (
        <div>
          <h2 className="text-xl font-semibold mb-4">Available</h2>
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
            {available.map((ach) => (
              <AchievementCard
                key={ach.type}
                title={ach.title}
                description={ach.description}
                icon={ach.icon}
                unlocked={false}
                requirement={ach.requirement}
              />
            ))}
          </div>
        </div>
      )}
    </>
  )
}
