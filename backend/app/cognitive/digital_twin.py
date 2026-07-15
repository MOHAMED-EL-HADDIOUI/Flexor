"""Cognitive Digital Twin — Personalized cognitive model for every user."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CognitiveState:
    attention: float = 50.0
    memory: float = 50.0
    reasoning: float = 50.0
    learning_speed: float = 1.0
    difficulty_adaptation: float = 0.5
    fatigue: float = 0.0
    improvement_trajectory: float = 0.0
    last_updated: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CognitiveDigitalTwin:
    def __init__(self):
        self._twins: dict[str, CognitiveState] = {}

    def get_or_create(self, user_id: str) -> CognitiveState:
        if user_id not in self._twins:
            self._twins[user_id] = CognitiveState()
        return self._twins[user_id]

    def update_from_attempt(self, user_id: str, attempt_data: dict):
        state = self.get_or_create(user_id)
        score = attempt_data.get("overall_score", 50)
        category = attempt_data.get("category", "")

        if "reasoning" in category or "critical" in category or "math" in category:
            state.reasoning = state.reasoning * 0.85 + score * 0.15
        elif "memory" in category:
            state.memory = state.memory * 0.85 + score * 0.15
        elif "coding" in category or "bug" in category:
            state.attention = state.attention * 0.85 + score * 0.15

        if score > 80:
            state.learning_speed = min(3.0, state.learning_speed + 0.05)
        elif score < 40:
            state.learning_speed = max(0.1, state.learning_speed - 0.05)

        time_taken = attempt_data.get("time_taken_seconds", 300)
        time_limit = attempt_data.get("time_limit_seconds", 300)
        efficiency = time_limit / max(time_taken, 1)
        state.difficulty_adaptation = state.difficulty_adaptation * 0.9 + efficiency * 0.1

        state.last_updated = datetime.now(timezone.utc)

    def predict_performance(self, user_id: str) -> dict:
        state = self.get_or_create(user_id)
        overall = (state.attention + state.memory + state.reasoning) / 3
        trajectory = state.improvement_trajectory

        return {
            "predicted_score": round(overall + trajectory * 7, 1),
            "confidence": round(max(0.3, min(0.9, 1 - state.fatigue)), 2),
            "optimal_difficulty": self._get_optimal_difficulty(overall),
            "estimated_improvement_per_week": round(trajectory * 7, 1),
        }

    def get_cognitive_profile(self, user_id: str) -> dict:
        state = self.get_or_create(user_id)
        return {
            "attention": round(state.attention, 1),
            "memory": round(state.memory, 1),
            "reasoning": round(state.reasoning, 1),
            "learning_speed": round(state.learning_speed, 2),
            "difficulty_adaptation": round(state.difficulty_adaptation, 2),
            "fatigue": round(state.fatigue, 1),
            "improvement_trajectory": round(state.improvement_trajectory, 2),
            "overall": round((state.attention + state.memory + state.reasoning) / 3, 1),
        }

    def detect_plateau(self, user_id: str, history: list[float]) -> dict:
        if len(history) < 10:
            return {"plateau": False, "reason": "Insufficient data"}
        recent = history[-5:]
        older = history[-10:-5]
        recent_avg = sum(recent) / len(recent)
        older_avg = sum(older) / len(older)
        change = abs(recent_avg - older_avg)
        return {"plateau": change < 2, "recent_avg": round(recent_avg, 1), "older_avg": round(older_avg, 1), "change": round(change, 1)}

    def _get_optimal_difficulty(self, overall: float) -> str:
        if overall < 30: return "easy"
        elif overall < 55: return "medium"
        elif overall < 80: return "hard"
        else: return "expert"
