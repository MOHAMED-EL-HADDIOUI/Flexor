"use client"

import { ChallengeContent } from "./challenge-content"
import { ChallengeTimer } from "./challenge-timer"
import { AnswerEditor } from "./answer-editor"
import { SubmitButton } from "./submit-button"
import { TimerWarning } from "./timer-warning"
import { ChallengeStart } from "./challenge-start"
import { PageHeader } from "./page-header"
import { Target } from "lucide-react"
import type { Challenge, Attempt } from "@/lib/types"

interface ChallengeDetailLayoutFullProps {
  challenge: Challenge
  attempt: Attempt | null
  answer: string
  timeLeft: number
  submitting: boolean
  onAnswerChange: (value: string) => void
  onStart: () => void
  onSubmit: () => void
  onTimeUp: () => void
}

export function ChallengeDetailLayoutFull({
  challenge,
  attempt,
  answer,
  timeLeft,
  submitting,
  onAnswerChange,
  onStart,
  onSubmit,
  onTimeUp,
}: ChallengeDetailLayoutFullProps) {
  return (
    <div className="max-w-3xl mx-auto px-6 py-8">
      <PageHeader
        title={challenge.title}
        description={`${challenge.category.replace("_", " ")} • ${challenge.difficulty}`}
        icon={Target}
      />

      <ChallengeContent
        title={challenge.title}
        description={challenge.description}
        category={challenge.category}
        difficulty={challenge.difficulty}
        prompt={challenge.prompt}
      />

      {attempt && timeLeft < 60 && timeLeft > 0 && (
        <TimerWarning type="warning" />
      )}

      {attempt && timeLeft === 0 && (
        <TimerWarning type="critical" />
      )}

      {attempt ? (
        <div className="glass-card p-6">
          <h3 className="font-semibold mb-3">Your Answer</h3>
          <AnswerEditor
            value={answer}
            onChange={onAnswerChange}
            disabled={timeLeft === 0 && !answer}
          />
          <div className="flex items-center justify-between mt-4">
            <ChallengeTimer
              totalSeconds={challenge.time_limit_seconds}
              onTimeUp={onTimeUp}
            />
            <SubmitButton
              onClick={onSubmit}
              loading={submitting}
              disabled={!answer.trim()}
            />
          </div>
        </div>
      ) : (
        <ChallengeStart timeLimit={challenge.time_limit_seconds} onStart={onStart} />
      )}
    </div>
  )
}
