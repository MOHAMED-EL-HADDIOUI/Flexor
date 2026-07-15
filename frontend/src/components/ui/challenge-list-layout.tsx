"use client"

import { ChallengeCard } from "./challenge-card"
import { FilterBar } from "./filter-bar"
import { EmptyState } from "./empty-state"
import { Target } from "lucide-react"

interface Challenge {
  id: string
  title: string
  description: string
  category: string
  difficulty: string
  time_limit_seconds: number
}

interface ChallengeListLayoutProps {
  challenges: Challenge[]
  loading: boolean
  category: string
  difficulty: string
  onCategoryChange: (value: string) => void
  onDifficultyChange: (value: string) => void
}

const categories = [
  { value: "", label: "All Categories" },
  { value: "writing", label: "Writing" },
  { value: "coding", label: "Coding" },
  { value: "critical_thinking", label: "Critical Thinking" },
  { value: "decision", label: "Decision Making" },
  { value: "memory", label: "Memory" },
  { value: "math", label: "Math" },
  { value: "communication", label: "Communication" },
  { value: "bug_fixing", label: "Bug Fixing" },
  { value: "system_design", label: "System Design" },
  { value: "product_design", label: "Product Design" },
  { value: "interview", label: "Interview" },
  { value: "presentation", label: "Presentation" },
]

const difficulties = [
  { value: "", label: "All Levels" },
  { value: "easy", label: "Easy" },
  { value: "medium", label: "Medium" },
  { value: "hard", label: "Hard" },
  { value: "expert", label: "Expert" },
]

export function ChallengeListLayout({
  challenges,
  loading,
  category,
  difficulty,
  onCategoryChange,
  onDifficultyChange,
}: ChallengeListLayoutProps) {
  return (
    <>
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
          <div className="animate-spin w-8 h-8 border-2 border-purple-400 border-t-transparent rounded-full" />
        </div>
      ) : challenges.length === 0 ? (
        <EmptyState
          icon={Target}
          title="No challenges found"
          description="Try different filters or check back later."
        />
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
          {challenges.map((challenge) => (
            <ChallengeCard
              key={challenge.id}
              id={challenge.id}
              title={challenge.title}
              description={challenge.description}
              category={challenge.category}
              difficulty={challenge.difficulty}
              timeLimit={challenge.time_limit_seconds}
            />
          ))}
        </div>
      )}
    </>
  )
}
