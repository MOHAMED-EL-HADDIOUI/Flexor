"use client"

import { OverallScore } from "./overall-score"
import { ScoreBreakdown } from "./score-breakdown"
import { ResultStats } from "./result-stats"
import { AIFeedback } from "./ai-feedback"
import { ResultActions } from "./result-actions"
import { PageHeader } from "./page-header"
import { Trophy } from "lucide-react"

interface ResultDetailLayoutFullProps {
  overallScore: number
  accuracy: number
  originality: number
  reasoning: number
  speed: number
  confidence: number
  timeTaken: number
  usedAIHint: boolean
  wordCount: number
  feedback: string
  challengeId: string
}

export function ResultDetailLayoutFull({
  overallScore,
  accuracy,
  originality,
  reasoning,
  speed,
  confidence,
  timeTaken,
  usedAIHint,
  wordCount,
  feedback,
  challengeId,
}: ResultDetailLayoutFullProps) {
  return (
    <div className="max-w-3xl mx-auto px-6 py-8">
      <PageHeader
        title="Challenge Result"
        description={overallScore >= 70 ? "Great work! Keep it up." : "Review your performance and try again."}
        icon={Trophy}
      />

      <OverallScore score={overallScore} />

      <div className="glass-card p-6 mb-6">
        <h3 className="font-semibold mb-4">Score Breakdown</h3>
        <ScoreBreakdown
          accuracy={accuracy}
          originality={originality}
          reasoning={reasoning}
          speed={speed}
          confidence={confidence}
        />
      </div>

      <ResultStats
        timeTaken={timeTaken}
        usedAIHint={usedAIHint}
        wordCount={wordCount}
      />

      {feedback && <AIFeedback feedback={feedback} className="mt-6" />}

      <ResultActions challengeId={challengeId} className="mt-6" />
    </div>
  )
}
