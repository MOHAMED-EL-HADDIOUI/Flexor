"use client"

import { ChallengeCard } from "./challenge-card"
import { FilterBar } from "./filter-bar"
import { EmptyState } from "./empty-state"
import { PageHeader } from "./page-header"
import { Target } from "lucide-react"
import type { Challenge, ChallengeCategory, Difficulty } from "@/lib/types"

interface ChallengeListLayoutFullProps {
  challenges: Challenge[]
  loading: boolean
  category: ChallengeCategory | ""
  difficulty: Difficulty | ""
  onCategoryChange: (value: ChallengeCategory | "") => void
  onDifficultyChange: (value: Difficulty | "") => void
}

const categories = [
  { value: "" as const, label: "All Categories" },
  { value: "writing" as const, label: "Writing" },
  { value: "coding" as const, label: "Coding" },
  { value: "critical_thinking" as const, label: "Critical Thinking" },
  { value: "decision" as const, label: "Decision Making" },
  { value: "memory" as const, label: "Memory" },
  { value: "math" as const, label: "Math" },
  { value: "communication" as const, label: "Communication" },
  { value: "bug_fixing" as const, label: "Bug Fixing" },
  { value: "system_design" as const, label: "System Design" },
  { value: "product_design" as const, label: "Product Design" },
  { value: "interview" as const, label: "Interview" },
  { value: "presentation" as const, label: "Presentation" },
]

const difficulties = [
  { value: "" as const, label: "All Levels" },
  { value: "easy" as const, label: "Easy" },
  { value: "medium" as const, label: "Medium" },
  { value: "hard" as const, label: "Hard" },
  { value: "expert" as const, label: "Expert" },
]

export function ChallengeListLayoutFull({
  challenges,
  loading,
  category,
  difficulty,
  onCategoryChange,
  onDifficultyChange,
}: ChallengeListLayoutFullProps) {
  return (
    <>
      <PageHeader title="Mental Reps" description="Choose a challenge to train your independent thinking" icon={Target} />

      <FilterBar
        categories={categories}
        difficulties={difficulties}
        selectedCategory={category}
        selectedDifficulty={difficulty}
        onCategoryChange={onCategoryChange}
        onDifficultyChange={onDifficultyChange}
        className="mb-8"
      />

      {loading ? (
        <div className="flex items-center justify-center py-20">
          <div className="relative">
            <div className="animate-spin w-8 h-8 border-2 border-purple-400 border-t-transparent rounded-full" />
            <div className="absolute inset-0 animate-spin w-8 h-8 border-2 border-blue-400 border-b-transparent rounded-full" style={{ animationDirection: "reverse", animationDuration: "1.5s" }} />
          </div>
        </div>
      ) : challenges.length === 0 ? (
        <EmptyState
          icon={Target}
          title="No challenges found"
          description="Try different filters or check back later."
        />
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {challenges.map((challenge, i) => (
            <div key={challenge.id} className="animate-fade-in-up" style={{ animationDelay: `${i * 50}ms` }}>
              <ChallengeCard
                id={challenge.id}
                title={challenge.title}
                description={challenge.description}
                category={challenge.category}
                difficulty={challenge.difficulty}
                timeLimit={challenge.time_limit_seconds}
              />
            </div>
          ))}
        </div>
      )}
    </>
  )
}
