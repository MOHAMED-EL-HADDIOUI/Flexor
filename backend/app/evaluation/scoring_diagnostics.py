"""Scoring Diagnostics — Validate and explain scoring algorithms."""
import statistics
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.challenge import ChallengeAttempt, AttemptStatus
from app.models.cognitive_profile import CognitiveDimensionScore


class ScoringDiagnostics:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_diagnostics(self, user_id: str) -> dict:
        attempts_result = await self.db.execute(
            select(ChallengeAttempt).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
            ).order_by(ChallengeAttempt.evaluated_at.desc()).limit(100)
        )
        attempts = attempts_result.scalars().all()

        if not attempts:
            return {"error": "No attempts found"}

        scores = [a.overall_score for a in attempts if a.overall_score is not None]
        accuracy = [a.accuracy_score for a in attempts if a.accuracy_score is not None]
        reasoning = [a.reasoning_score for a in attempts if a.reasoning_score is not None]
        speed = [a.speed_score for a in attempts if a.speed_score is not None]

        return {
            "total_attempts": len(attempts),
            "score_distribution": self._analyze_distribution(scores),
            "stability": self._analyze_stability(scores),
            "calibration": self._analyze_calibration(attempts),
            "drift": self._detect_drift(scores),
            "component_analysis": {
                "accuracy": self._analyze_component(accuracy),
                "reasoning": self._analyze_component(reasoning),
                "speed": self._analyze_component(speed),
            },
        }

    async def get_distribution(self, user_id: str) -> dict:
        attempts_result = await self.db.execute(
            select(ChallengeAttempt.overall_score).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
            )
        )
        scores = [r[0] for r in attempts_result.all() if r[0] is not None]

        if not scores:
            return {"error": "No scores found"}

        bins = {"0-20": 0, "20-40": 0, "40-60": 0, "60-80": 0, "80-100": 0}
        for s in scores:
            if s < 20: bins["0-20"] += 1
            elif s < 40: bins["20-40"] += 1
            elif s < 60: bins["40-60"] += 1
            elif s < 80: bins["60-80"] += 1
            else: bins["80-100"] += 1

        return {
            "mean": round(statistics.mean(scores), 2),
            "median": round(statistics.median(scores), 2),
            "stdev": round(statistics.stdev(scores), 2) if len(scores) > 1 else 0,
            "min": round(min(scores), 2),
            "max": round(max(scores), 2),
            "distribution": bins,
            "total": len(scores),
        }

    async def get_fairness(self) -> dict:
        dims_result = await self.db.execute(select(CognitiveDimensionScore))
        dims = dims_result.scalars().all()

        dim_scores = {}
        for d in dims:
            dim_name = d.dimension.value
            if dim_name not in dim_scores:
                dim_scores[dim_name] = []
            dim_scores[dim_name].append(d.score)

        fairness = {}
        for dim, scores in dim_scores.items():
            if len(scores) > 1:
                fairness[dim] = {
                    "mean": round(statistics.mean(scores), 2),
                    "stdev": round(statistics.stdev(scores), 2),
                    "min": round(min(scores), 2),
                    "max": round(max(scores), 2),
                    "count": len(scores),
                }

        return fairness

    def _analyze_distribution(self, scores: list[float]) -> dict:
        if not scores:
            return {}
        return {
            "mean": round(statistics.mean(scores), 2),
            "median": round(statistics.median(scores), 2),
            "stdev": round(statistics.stdev(scores), 2) if len(scores) > 1 else 0,
            "skewness": self._calculate_skewness(scores),
        }

    def _analyze_stability(self, scores: list[float]) -> dict:
        if len(scores) < 10:
            return {"stable": True, "reason": "Not enough data"}
        recent = scores[:len(scores)//2]
        older = scores[len(scores)//2:]
        recent_std = statistics.stdev(recent) if len(recent) > 1 else 0
        older_std = statistics.stdev(older) if len(older) > 1 else 0
        return {
            "stable": abs(recent_std - older_std) < 5,
            "recent_stdev": round(recent_std, 2),
            "older_stdev": round(older_std, 2),
        }

    def _analyze_calibration(self, attempts: list) -> dict:
        return {"note": "Calibration analysis requires ground truth labels"}

    def _detect_drift(self, scores: list[float]) -> dict:
        if len(scores) < 20:
            return {"drift": False, "reason": "Not enough data"}
        first_half = scores[len(scores)//2:]
        second_half = scores[:len(scores)//2]
        first_mean = statistics.mean(first_half)
        second_mean = statistics.mean(second_half)
        drift = abs(second_mean - first_mean) > 10
        return {"drift": drift, "first_half_mean": round(first_mean, 2), "second_half_mean": round(second_mean, 2)}

    def _analyze_component(self, values: list[float]) -> dict:
        if not values:
            return {}
        return {"mean": round(statistics.mean(values), 2), "stdev": round(statistics.stdev(values), 2) if len(values) > 1 else 0}

    def _calculate_skewness(self, scores: list[float]) -> float:
        if len(scores) < 3:
            return 0.0
        mean = statistics.mean(scores)
        stdev = statistics.stdev(scores)
        if stdev == 0:
            return 0.0
        n = len(scores)
        return round(sum(((x - mean) / stdev) ** 3 for x in scores) * n / ((n - 1) * (n - 2)), 4)
