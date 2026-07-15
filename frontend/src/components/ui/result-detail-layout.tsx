"use client"

import { OverallScore } from "./overall-score"
import { ScoreBreakdown } from "./score-breakdown"
import { ResultStats } from "./result-stats"
import { AIFeedback } from "./ai-feedback"
import { ResultActions } from "./result-actions"

interface ResultDetailLayoutProps {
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

export function ResultDetailLayout({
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
}: ResultDetailLayoutProps) {
  return (
    <div className="max-w-3xl mx-auto">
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
