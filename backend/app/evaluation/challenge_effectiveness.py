"""Challenge Evaluator — Measure challenge effectiveness."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus


class ChallengeEvaluator:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_effectiveness(self, challenge_id: str) -> dict:
        result = await self.db.execute(select(Challenge).where(Challenge.id == challenge_id))
        challenge = result.scalar_one_or_none()
        if not challenge:
            return {"error": "Challenge not found"}

        attempts_result = await self.db.execute(
            select(ChallengeAttempt).where(ChallengeAttempt.challenge_id == challenge_id)
        )
        attempts = attempts_result.scalars().all()

        total = len(attempts)
        completed = len([a for a in attempts if a.status == AttemptStatus.evaluated])
        abandoned = len([a for a in attempts if a.status == AttemptStatus.in_progress])
        scores = [a.overall_score for a in attempts if a.overall_score is not None]
        times = [a.time_taken_seconds for a in attempts if a.time_taken_seconds is not None]

        completion_rate = (completed / total * 100) if total > 0 else 0
        abandonment_rate = (abandoned / total * 100) if total > 0 else 0
        avg_score = sum(scores) / len(scores) if scores else 0
        avg_time = sum(times) / len(times) if times else 0

        score_distribution = {"excellent": 0, "good": 0, "average": 0, "poor": 0}
        for s in scores:
            if s >= 80: score_distribution["excellent"] += 1
            elif s >= 60: score_distribution["good"] += 1
            elif s >= 40: score_distribution["average"] += 1
            else: score_distribution["poor"] += 1

        effectiveness_score = (completion_rate * 0.3 + (100 - abandonment_rate) * 0.2 + avg_score * 0.5)

        return {
            "challenge_id": challenge_id,
            "title": challenge.title,
            "category": challenge.category.value,
            "difficulty": challenge.difficulty.value,
            "total_attempts": total,
            "completion_rate": round(completion_rate, 1),
            "abandonment_rate": round(abandonment_rate, 1),
            "avg_score": round(avg_score, 1),
            "avg_time_seconds": round(avg_time, 0),
            "score_distribution": score_distribution,
            "effectiveness_score": round(effectiveness_score, 1),
            "recommendation": self._get_recommendation(effectiveness_score, completion_rate, avg_score),
        }

    async def get_all_effectiveness(self) -> list[dict]:
        result = await self.db.execute(select(Challenge).where(Challenge.is_active == True))
        challenges = result.scalars().all()
        results = []
        for ch in challenges:
            eff = await self.get_effectiveness(ch.id)
            results.append(eff)
        return sorted(results, key=lambda x: x.get("effectiveness_score", 0), reverse=True)

    def _get_recommendation(self, effectiveness: float, completion_rate: float, avg_score: float) -> str:
        if effectiveness >= 70:
            return "Effective challenge — keep as is"
        elif completion_rate < 30:
            return "Too difficult — consider simplifying"
        elif avg_score > 85:
            return "Too easy — consider increasing difficulty"
        elif effectiveness < 40:
            return "Ineffective — consider retiring or redesigning"
        else:
            return "Moderate effectiveness — monitor and iterate"
