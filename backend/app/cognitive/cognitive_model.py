"""Cognitive Model — Model cognitive abilities and progression."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
import math


@dataclass
class CognitiveAbility:
    name: str
    score: float = 50.0
    confidence: float = 0.5
    history: list[float] = field(default_factory=list)
    last_practiced: datetime | None = None


class CognitiveModel:
    def __init__(self):
        self._abilities: dict[str, dict[str, CognitiveAbility]] = {}

    def get_ability(self, user_id: str, ability_name: str) -> CognitiveAbility:
        if user_id not in self._abilities:
            self._abilities[user_id] = {}
        if ability_name not in self._abilities[user_id]:
            self._abilities[user_id][ability_name] = CognitiveAbility(name=ability_name)
        return self._abilities[user_id][ability_name]

    def update_ability(self, user_id: str, ability_name: str, new_score: float):
        ability = self.get_ability(user_id, ability_name)
        old_score = ability.score
        ability.score = old_score * 0.85 + new_score * 0.15
        ability.confidence = min(0.95, ability.confidence + 0.05)
        ability.history.append(ability.score)
        if len(ability.history) > 100:
            ability.history = ability.history[-100:]
        ability.last_practiced = datetime.now(timezone.utc)

    def get_progression(self, user_id: str, ability_name: str) -> dict:
        ability = self.get_ability(user_id, ability_name)
        if len(ability.history) < 2:
            return {"trend": "insufficient_data"}
        recent = ability.history[-5:]
        older = ability.history[-10:-5] if len(ability.history) >= 10 else ability.history[:5]
        recent_avg = sum(recent) / len(recent)
        older_avg = sum(older) / len(older) if older else recent_avg
        return {
            "current": round(ability.score, 1),
            "trend": "improving" if recent_avg > older_avg + 2 else "declining" if recent_avg < older_avg - 2 else "stable",
            "change": round(recent_avg - older_avg, 1),
            "confidence": round(ability.confidence, 2),
        }

    def predict_decay(self, user_id: str, ability_name: str, days: int) -> dict:
        ability = self.get_ability(user_id, ability_name)
        decay_rate = 0.05
        predicted = ability.score * math.exp(-decay_rate * days)
        return {
            "current": round(ability.score, 1),
            "predicted": round(max(20, predicted), 1),
            "days": days,
            "retention": round(predicted / max(ability.score, 1), 2),
        }
