"use client"

import { useEffect, useState, useRef, Suspense } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { LoadingPage } from "@/components/ui/loading-spinner"
import { ChallengeDetailLayoutFull } from "@/components/ui/challenge-detail-layout-full"
import type { Challenge, Attempt } from "@/lib/types"

function ChallengeContent({ params }: { params: Promise<{ id: string }> }) {
  const router = useRouter()
  const [id, setId] = useState<string | null>(null)
  const [challenge, setChallenge] = useState<Challenge | null>(null)
  const [attempt, setAttempt] = useState<Attempt | null>(null)
  const [answer, setAnswer] = useState("")
  const [timeLeft, setTimeLeft] = useState(0)
  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const timerRef = useRef<NodeJS.Timeout | null>(null)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }
    params.then(p => setId(p.id))
  }, [params, router])

  useEffect(() => {
    if (!id) return
    const load = async () => {
      try {
        const data = await api.challenges.get(id)
        setChallenge(data)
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
  }, [id, router])

  const startChallenge = async () => {
    if (!id || !challenge) return
    try {
      const att = await api.challenges.start(id)
      setAttempt(att)
      setTimeLeft(challenge.time_limit_seconds)

      timerRef.current = setInterval(() => {
        setTimeLeft((prev) => {
          if (prev <= 1) {
            if (timerRef.current) clearInterval(timerRef.current)
            return 0
          }
          return prev - 1
        })
      }, 1000)
    } catch (e: unknown) {
      const msg = e instanceof Error ? e.message : "Failed to start"
      alert(msg)
    }
  }

  const submitAnswer = async () => {
    if (!attempt || !answer.trim() || !id) return
    setSubmitting(true)
    if (timerRef.current) clearInterval(timerRef.current)
    try {
      const result = await api.challenges.submit(attempt.id, answer)
      router.push(`/challenges/${id}/result?attemptId=${result.id}`)
    } catch (e: unknown) {
      const msg = e instanceof Error ? e.message : "Submit failed"
      alert(msg)
      setSubmitting(false)
    }
  }

  useEffect(() => {
    return () => {
      if (timerRef.current) clearInterval(timerRef.current)
    }
  }, [])

  if (loading) return <LoadingPage />
  if (!challenge) return <div className="min-h-screen flex items-center justify-center text-muted-foreground">Challenge not found</div>

  return (
    <ChallengeDetailLayoutFull
      challenge={challenge}
      attempt={attempt}
      answer={answer}
      timeLeft={timeLeft}
      submitting={submitting}
      onAnswerChange={setAnswer}
      onStart={startChallenge}
      onSubmit={submitAnswer}
      onTimeUp={() => {}}
    />
  )
}

export default function ChallengePage({ params }: { params: Promise<{ id: string }> }) {
  return (
    <Suspense fallback={<LoadingPage />}>
      <ChallengeContent params={params} />
    </Suspense>
  )
}
