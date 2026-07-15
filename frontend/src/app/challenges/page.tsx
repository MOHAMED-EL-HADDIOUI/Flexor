"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { LoadingPage } from "@/components/ui/loading-spinner"
import { ChallengeListLayoutFull } from "@/components/ui/challenge-list-layout-full"
import type { Challenge, ChallengeCategory, Difficulty } from "@/lib/types"

export default function ChallengesPage() {
  const router = useRouter()
  const [challenges, setChallenges] = useState<Challenge[]>([])
  const [category, setCategory] = useState<ChallengeCategory | "">("")
  const [difficulty, setDifficulty] = useState<Difficulty | "">("")
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }

    const load = async () => {
      setLoading(true)
      try {
        const params: { category?: string; difficulty?: string } = {}
        if (category) params.category = category
        if (difficulty) params.difficulty = difficulty
        const data = await api.challenges.list(params)
        setChallenges(data)
      } catch (e: unknown) {
        console.error(e)
        const msg = e instanceof Error ? e.message : ""
        if (msg.includes("Invalid token") || msg.includes("401")) {
          localStorage.removeItem("token"); router.push("/login")
        }
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [category, difficulty, router])

  if (loading) return <LoadingPage />

  return (
    <ChallengeListLayoutFull
      challenges={challenges}
      loading={loading}
      category={category}
      difficulty={difficulty}
      onCategoryChange={setCategory}
      onDifficultyChange={setDifficulty}
    />
  )
}
