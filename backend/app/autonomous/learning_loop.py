"""Learning Loop — Self-improving optimization system."""
import statistics
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus
from app.models.cognitive_profile import CognitiveDimensionScore


class LearningLoop:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def analyze_performance(self, user_id: str) -> dict:
        attempts_result = await self.db.execute(
            select(ChallengeAttempt).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
            ).order_by(ChallengeAttempt.evaluated_at.desc()).limit(100)
        )
        attempts = attempts_result.scalars().all()

        if not attempts:
            return {"status": "insufficient_data"}

        scores = [a.overall_score for a in attempts if a.overall_score is not None]
        recent = scores[:len(scores)//2] if len(scores) > 1 else scores
        older = scores[len(scores)//2:] if len(scores) > 1 else scores

        recent_avg = statistics.mean(recent) if recent else 0
        older_avg = statistics.mean(older) if older else 0
        trend = recent_avg - older_avg

        return {
            "user_id": user_id,
            "total_attempts": len(attempts),
            "current_average": round(recent_avg, 2),
            "historical_average": round(older_avg, 2),
            "trend": round(trend, 2),
            "trend_direction": "improving" if trend > 2 else "declining" if trend < -2 else "stable",
            "score_variance": round(statistics.stdev(scores), 2) if len(scores) > 1 else 0,
        }

    async def detect_weak_recommendations(self) -> list[dict]:
        challenges_result = await self.db.execute(select(Challenge).where(Challenge.is_active == True))
        challenges = challenges_result.scalars().all()

        weak = []
        for ch in challenges:
            attempts_result = await self.db.execute(
                select(ChallengeAttempt).where(
                    ChallengeAttempt.challenge_id == ch.id,
                    ChallengeAttempt.status == AttemptStatus.evaluated,
                )
            )
            attempts = attempts_result.scalars().all()
            if len(attempts) < 5:
                continue

            scores = [a.overall_score for a in attempts if a.overall_score is not None]
            if not scores:
                continue

            avg = statistics.mean(scores)
            completion_rate = len(attempts) / max(len(attempts), 1)

            if avg < 40 or completion_rate < 0.3:
                weak.append({
                    "challenge_id": ch.id,
                    "title": ch.title,
                    "avg_score": round(avg, 1),
                    "issue": "low_score" if avg < 40 else "low_completion",
                })

        return weak

    async def suggest_improvements(self) -> list[dict]:
        suggestions = []

        weak = await self.detect_weak_recommendations()
        for w in weak:
            suggestions.append({
                "type": "challenge_improvement",
                "target": w["challenge_id"],
                "suggestion": f"Review challenge '{w['title']}' — {w['issue']} (avg score: {w['avg_score']})",
                "priority": "high" if w["avg_score"] < 30 else "medium",
            })

        return suggestions

    async def generate_hypotheses(self) -> list[dict]:
        return [
            {"hypothesis": "Increasing difficulty variety improves engagement", "status": "untested", "metric": "engagement_score"},
            {"hypothesis": "Personalized coaching messages improve independence", "status": "untested", "metric": "independence_rate"},
            {"hypothesis": "Spaced repetition improves long-term retention", "status": "untested", "metric": "retention_rate"},
        ]
