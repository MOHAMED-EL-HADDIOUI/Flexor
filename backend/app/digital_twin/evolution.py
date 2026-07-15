"""Twin Evolution Engine — Continuous learning and personality adaptation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import math


@dataclass
class CognitiveTwin:
    user_id: str
    personality: dict[str, float] = field(default_factory=lambda: {"openness": 0.5, "conscientiousness": 0.5, "extraversion": 0.5, "agreeableness": 0.5, "neuroticism": 0.5})
    cognitive_profile: dict[str, float] = field(default_factory=dict)
    learning_style: str = "visual"
    motivation_type: str = "intrinsic"
    adaptation_rate: float = 0.1
    evolution_history: list[dict] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    last_updated: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class TwinEvolutionEngine:
    def __init__(self):
        self._twins: dict[str, CognitiveTwin] = {}

    def get_or_create(self, user_id: str) -> CognitiveTwin:
        if user_id not in self._twins:
            self._twins[user_id] = CognitiveTwin(user_id=user_id)
        return self._twins[user_id]

    async def evolve_from_behavior(self, user_id: str, behavior_data: dict) -> dict:
        twin = self.get_or_create(user_id)

        if "response_time" in behavior_data:
            rt = behavior_data["response_time"]
            if rt < 30:
                twin.personality["conscientiousness"] = min(1.0, twin.personality["conscientiousness"] + 0.02)
            elif rt > 300:
                twin.personality["conscientiousness"] = max(0.0, twin.personality["conscientiousness"] - 0.02)

        if "hint_usage" in behavior_data:
            hints = behavior_data["hint_usage"]
            if hints > 3:
                twin.personality["neuroticism"] = min(1.0, twin.personality["neuroticism"] + 0.01)
            elif hints == 0:
                twin.personality["conscientiousness"] = min(1.0, twin.personality["conscientiousness"] + 0.02)

        if "challenge_completion" in behavior_data:
            completed = behavior_data["challenge_completion"]
            if completed > 5:
                twin.personality["extraversion"] = min(1.0, twin.personality["extraversion"] + 0.01)

        if "score_trend" in behavior_data:
            trend = behavior_data["score_trend"]
            if trend > 5:
                twin.adaptation_rate = min(0.3, twin.adaptation_rate + 0.01)
            elif trend < -5:
                twin.adaptation_rate = max(0.05, twin.adaptation_rate - 0.01)

        twin.evolution_history.append({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "changes": behavior_data,
            "personality_snapshot": dict(twin.personality),
        })

        if len(twin.evolution_history) > 500:
            twin.evolution_history = twin.evolution_history[-500:]

        twin.last_updated = datetime.now(timezone.utc)

        return {
            "user_id": user_id,
            "personality": {k: round(v, 3) for k, v in twin.personality.items()},
            "learning_style": twin.learning_style,
            "adaptation_rate": round(twin.adaptation_rate, 3),
            "evolution_events": len(twin.evolution_history),
        }

    async def predict_trajectory(self, user_id: str, days: int = 30) -> dict:
        twin = self.get_or_create(user_id)
        if len(twin.evolution_history) < 5:
            return {"status": "insufficient_data"}

        recent = twin.evolution_history[-10:]
        personality_changes = {}
        for key in twin.personality:
            values = [e["personality_snapshot"].get(key, 0.5) for e in recent if key in e.get("personality_snapshot", {})]
            if len(values) >= 2:
                trend = (values[-1] - values[0]) / len(values)
                personality_changes[key] = round(trend * days, 3)

        return {
            "projected_personality": {k: round(max(0, min(1, twin.personality[k] + v)), 3) for k, v in personality_changes.items()},
            "trends": personality_changes,
            "confidence": round(min(0.9, len(twin.evolution_history) * 0.01), 2),
        }

    async def get_twin_profile(self, user_id: str) -> dict:
        twin = self.get_or_create(user_id)
        return {
            "user_id": user_id,
            "personality": {k: round(v, 3) for k, v in twin.personality.items()},
            "cognitive_profile": twin.cognitive_profile,
            "learning_style": twin.learning_style,
            "motivation_type": twin.motivation_type,
            "adaptation_rate": round(twin.adaptation_rate, 3),
            "evolution_events": len(twin.evolution_history),
            "created_at": twin.created_at.isoformat(),
            "last_updated": twin.last_updated.isoformat(),
        }
