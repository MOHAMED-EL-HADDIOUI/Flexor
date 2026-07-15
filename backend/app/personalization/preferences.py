"""Preference Learner — Learn and adapt to user preferences."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus
from app.models.cognitive_profile import CognitiveDimensionScore


class PreferenceLearner:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def learn_preferences(self, user_id: str) -> dict:
        attempts_result = await self.db.execute(
            select(ChallengeAttempt, Challenge)
            .join(Challenge, ChallengeAttempt.challenge_id == Challenge.id)
            .where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
            ).order_by(ChallengeAttempt.evaluated_at.desc()).limit(50)
        )
        attempts = attempts_result.all()

        if not attempts:
            return self._default_preferences()

        difficulties = [a[1].difficulty.value for a in attempts]
        categories = [a[1].category.value for a in attempts]
        times = [a[0].time_taken_seconds for a in attempts if a[0].time_taken_seconds]
        scores = [a[0].overall_score for a in attempts if a[0].overall_score]

        pref_difficulty = self._most_common(difficulties)
        pref_category = self._most_common(categories)
        avg_time = sum(times) / len(times) if times else 300

        if avg_time < 120:
            pref_length = "short"
        elif avg_time < 300:
            pref_length = "medium"
        else:
            pref_length = "long"

        scores_by_diff = {}
        for a in attempts:
            d = a[1].difficulty.value
            s = a[0].overall_score or 0
            if d not in scores_by_diff:
                scores_by_diff[d] = []
            scores_by_diff[d].append(s)

        best_diff = max(scores_by_diff.items(), key=lambda x: sum(x[1]) / len(x[1]) if x[1] else 0, key=lambda x: 0)[0] if scores_by_diff else "medium"

        return {
            "preferred_difficulty": pref_difficulty,
            "preferred_category": pref_category,
            "preferred_length": pref_length,
            "optimal_difficulty": best_diff,
            "learning_cadence": self._infer_cadence(attempts),
            "feedback_format": "detailed" if len(attempts) > 20 else "concise",
        }

    async def get_preferences(self, user_id: str) -> dict:
        return await self.learn_preferences(user_id)

    def _default_preferences(self) -> dict:
        return {
            "preferred_difficulty": "medium",
            "preferred_category": "coding",
            "preferred_length": "medium",
            "optimal_difficulty": "medium",
            "learning_cadence": "daily",
            "feedback_format": "concise",
        }

    def _most_common(self, items: list) -> str:
        if not items:
            return "unknown"
        return max(set(items), key=items.count)

    def _infer_cadence(self, attempts: list) -> str:
        if len(attempts) < 3:
            return "unknown"
        dates = sorted(set(a[0].evaluated_at.date() for a in attempts if a[0].evaluated_at))
        if len(dates) < 2:
            return "occasional"
        gaps = [(dates[i+1] - dates[i]).days for i in range(len(dates)-1)]
        avg_gap = sum(gaps) / len(gaps)
        if avg_gap <= 1:
            return "daily"
        elif avg_gap <= 3:
            return "frequent"
        elif avg_gap <= 7:
            return "weekly"
        else:
            return "occasional"
