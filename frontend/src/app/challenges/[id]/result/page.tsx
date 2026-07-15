"use client"

import { useEffect, useState, Suspense } from "react"
import { useSearchParams } from "next/navigation"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { LoadingPage } from "@/components/ui/loading-spinner"
import { ResultDetailLayoutFull } from "@/components/ui/result-detail-layout-full"
import type { Attempt } from "@/lib/types"

function ResultContent({ params }: { params: Promise<{ id: string }> }) {
  const router = useRouter()
  const searchParams = useSearchParams()
  const attemptId = searchParams.get("attemptId")
  const [attempt, setAttempt] = useState<Attempt | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [challengeId, setChallengeId] = useState<string | null>(null)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    params.then(p => setChallengeId(p.id))
  }, [params, router])

  useEffect(() => {
    if (!attemptId) {
      setLoading(false)
      return
    }
    const load = async () => {
      try {
        const data = await api.challenges.getAttempt(attemptId)
        setAttempt(data)
      } catch (e: unknown) {
        console.error("Failed to load attempt:", e)
        const msg = e instanceof Error ? e.message : "Failed to load"
        setError(msg)
        if (msg.includes("Invalid token") || msg.includes("401")) {
          localStorage.removeItem("token"); router.push("/login")
        }
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [attemptId, router])

  if (loading) return <LoadingPage />

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="glass-card p-8 text-center max-w-md">
          <p className="text-destructive mb-2">Failed to load result</p>
          <p className="text-sm text-muted-foreground">{error}</p>
          {!attemptId && <p className="text-xs text-muted-foreground mt-2">Missing attemptId in URL</p>}
        </div>
      </div>
    )
  }

  if (!attempt) return <div className="min-h-screen flex items-center justify-center text-muted-foreground">Result not found</div>

  return (
    <ResultDetailLayoutFull
      overallScore={attempt.overall_score || 0}
      accuracy={attempt.accuracy_score || 0}
      originality={attempt.originality_score || 0}
      reasoning={attempt.reasoning_score || 0}
      speed={attempt.speed_score || 0}
      confidence={attempt.confidence_score || 0}
      timeTaken={attempt.time_taken_seconds || 0}
      usedAIHint={attempt.used_ai_hint || false}
      wordCount={attempt.ai_evaluation?.breakdown?.word_count || 0}
      feedback={attempt.ai_evaluation?.feedback || ""}
      challengeId={challengeId || ""}
    />
  )
}

export default function ResultPage({ params }: { params: Promise<{ id: string }> }) {
  return (
    <Suspense fallback={<LoadingPage />}>
      <ResultContent params={params} />
    </Suspense>
  )
}
