"""Fairness Auditor — Audit recommendations for bias."""
import statistics
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.challenge import ChallengeAttempt, Challenge, AttemptStatus


class FairnessAuditor:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def audit(self) -> dict:
        challenges_result = await self.db.execute(select(Challenge).where(Challenge.is_active == True))
        challenges = {c.id: c for c in challenges_result.scalars().all()}

        attempts_result = await self.db.execute(
            select(ChallengeAttempt).where(ChallengeAttempt.status == AttemptStatus.evaluated)
        )
        attempts = attempts_result.scalars().all()

        category_bias = self._analyze_category_bias(attempts, challenges)
        difficulty_bias = self._analyze_difficulty_bias(attempts, challenges)

        return {
            "category_bias": category_bias,
            "difficulty_bias": difficulty_bias,
            "overall_fairness_score": self._calculate_fairness_score(category_bias, difficulty_bias),
        }

    def _analyze_category_bias(self, attempts, challenges) -> dict:
        cat_scores = {}
        for a in attempts:
            ch = challenges.get(a.challenge_id)
            if ch and a.overall_score is not None:
                cat = ch.category.value
                if cat not in cat_scores:
                    cat_scores[cat] = []
                cat_scores[cat].append(a.overall_score)

        analysis = {}
        for cat, scores in cat_scores.items():
            if len(scores) >= 3:
                analysis[cat] = {
                    "mean": round(statistics.mean(scores), 2),
                    "stdev": round(statistics.stdev(scores), 2) if len(scores) > 1 else 0,
                    "count": len(scores),
                }

        means = [v["mean"] for v in analysis.values()]
        if means:
            overall_mean = statistics.mean(means)
            max_deviation = max(abs(m - overall_mean) for m in means)
            analysis["_summary"] = {
                "overall_mean": round(overall_mean, 2),
                "max_deviation": round(max_deviation, 2),
                "fair": max_deviation < 15,
            }

        return analysis

    def _analyze_difficulty_bias(self, attempts, challenges) -> dict:
        diff_scores = {}
        for a in attempts:
            ch = challenges.get(a.challenge_id)
            if ch and a.overall_score is not None:
                diff = ch.difficulty.value
                if diff not in diff_scores:
                    diff_scores[diff] = []
                diff_scores[diff].append(a.overall_score)

        analysis = {}
        for diff, scores in diff_scores.items():
            if len(scores) >= 3:
                analysis[diff] = {
                    "mean": round(statistics.mean(scores), 2),
                    "count": len(scores),
                }

        return analysis

    def _calculate_fairness_score(self, category_bias: dict, difficulty_bias: dict) -> float:
        scores = []
        if "_summary" in category_bias:
            scores.append(100 - category_bias["_summary"]["max_deviation"])
        return round(statistics.mean(scores), 1) if scores else 50.0
