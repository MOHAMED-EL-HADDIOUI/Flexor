"""Progression Engine — Track and predict cognitive progression."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.challenge import ChallengeAttempt, AttemptStatus


class ProgressionEngine:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_progression(self, user_id: str, days: int = 30) -> dict:
        now = datetime.now(timezone.utc)
        start = now - timedelta(days=days)

        result = await self.db.execute(
            select(ChallengeAttempt).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
                ChallengeAttempt.evaluated_at >= start,
            ).order_by(ChallengeAttempt.evaluated_at)
        )
        attempts = result.scalars().all()

        if not attempts:
            return {"status": "no_data"}

        scores = [a.overall_score for a in attempts if a.overall_score is not None]
        dates = [a.evaluated_at.date() for a in attempts if a.evaluated_at]

        daily_scores = {}
        for a in attempts:
            if a.overall_score is not None and a.evaluated_at:
                date = a.evaluated_at.date()
                if date not in daily_scores:
                    daily_scores[date] = []
                daily_scores[date].append(a.overall_score)

        daily_avg = {d: sum(s)/len(s) for d, s in daily_scores.items()}

        return {
            "period_days": days,
            "total_attempts": len(attempts),
            "score_range": {"min": round(min(scores), 1), "max": round(max(scores), 1), "avg": round(sum(scores)/len(scores), 1)},
            "daily_average": {d.isoformat(): round(v, 1) for d, v in sorted(daily_avg.items())},
            "active_days": len(daily_scores),
            "consistency": round(len(daily_scores) / max(days, 1) * 100, 1),
        }

    async def detect_improvement(self, user_id: str) -> dict:
        result = await self.db.execute(
            select(ChallengeAttempt).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
            ).order_by(ChallengeAttempt.evaluated_at.desc()).limit(50)
        )
        attempts = result.scalars().all()

        if len(attempts) < 10:
            return {"improvement": False, "reason": "Insufficient data"}

        scores = [a.overall_score for a in attempts if a.overall_score is not None]
        first_half = scores[len(scores)//2:]
        second_half = scores[:len(scores)//2]

        first_avg = sum(first_half) / len(first_half) if first_half else 0
        second_avg = sum(second_half) / len(second_half) if second_half else 0

        improvement = second_avg - first_avg
        return {
            "improvement": improvement > 3,
            "improvement_amount": round(improvement, 1),
            "first_half_avg": round(first_avg, 1),
            "second_half_avg": round(second_avg, 1),
        }
