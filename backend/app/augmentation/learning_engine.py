"""Learning Acceleration Engine — Optimize skill acquisition, memory retention, expertise development."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import math


@dataclass
class LearningSession:
    user_id: str
    skill: str
    duration_minutes: int
    score_before: float
    score_after: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class LearningAccelerationEngine:
    def __init__(self):
        self._sessions: list[LearningSession] = []
        self._retention_models: dict[str, dict] = {}

    async def optimize_learning(self, user_id: str, skill: str, current_level: float) -> dict:
        optimal_difficulty = min(100, current_level + 10)
        optimal_session_length = 25 if current_level < 50 else 45
        spaced_repetition_interval = max(1, int(math.log(100 / max(current_level, 1)) * 3))

        return {
            "skill": skill,
            "optimal_difficulty": round(optimal_difficulty, 1),
            "optimal_session_length": optimal_session_length,
            "spaced_repetition_days": spaced_repetition_interval,
            "recommendation": f"Practice {skill} for {optimal_session_length} minutes at difficulty {optimal_difficulty:.0f}",
        }

    async def predict_retention(self, user_id: str, skill: str, days_since_practice: int) -> dict:
        retention_rate = math.exp(-0.05 * days_since_practice)
        return {
            "skill": skill,
            "days_since_practice": days_since_practice,
            "retention_rate": round(retention_rate, 3),
            "predicted_level": round(retention_rate * 100, 1),
            "recommendation": "Review now" if retention_rate < 0.5 else "Still fresh",
        }

    async def accelerate_expertise(self, user_id: str, current_expertise: dict) -> dict:
        priorities = sorted(current_expertise.items(), key=lambda x: x[1])[:3]
        return {
            "focus_areas": [{"skill": s, "level": l} for s, l in priorities],
            "strategy": "Deliberate practice on weakest areas",
            "estimated_timeline": "4-6 weeks to reach proficiency",
        }

    def record_session(self, user_id: str, skill: str, duration: int, score_before: float, score_after: float):
        self._sessions.append(LearningSession(
            user_id=user_id, skill=skill, duration_minutes=duration,
            score_before=score_before, score_after=score_after,
        ))

    def get_sessions(self, user_id: str | None = None) -> list[dict]:
        sessions = self._sessions
        if user_id:
            sessions = [s for s in sessions if s.user_id == user_id]
        return [{"skill": s.skill, "duration": s.duration_minutes, "improvement": round(s.score_after - s.score_before, 1)} for s in sessions[-20:]]
