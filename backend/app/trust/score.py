"""Trust Score Engine — Calculate agent reliability, prediction accuracy, safety history."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class TrustScore:
    entity_id: str
    entity_type: str
    reliability: float = 0.5
    accuracy: float = 0.5
    safety: float = 1.0
    overall: float = 0.5


class TrustScoreEngine:
    def __init__(self):
        self._scores: dict[str, TrustScore] = {}

    def calculate_trust(self, entity_id: str, entity_type: str, metrics: dict) -> dict:
        reliability = metrics.get("reliability", 0.5)
        accuracy = metrics.get("accuracy", 0.5)
        safety = metrics.get("safety", 1.0)
        overall = reliability * 0.4 + accuracy * 0.4 + safety * 0.2

        score = TrustScore(
            entity_id=entity_id,
            entity_type=entity_type,
            reliability=reliability,
            accuracy=accuracy,
            safety=safety,
            overall=overall,
        )
        self._scores[entity_id] = score

        return {
            "entity_id": entity_id,
            "overall_trust": round(overall, 3),
            "reliability": round(reliability, 3),
            "accuracy": round(accuracy, 3),
            "safety": round(safety, 3),
            "level": "high" if overall > 0.8 else "medium" if overall > 0.5 else "low",
        }

    def get_trust(self, entity_id: str) -> dict | None:
        score = self._scores.get(entity_id)
        if not score:
            return None
        return {"entity_id": score.entity_id, "overall": round(score.overall, 3), "level": "high" if score.overall > 0.8 else "medium" if score.overall > 0.5 else "low"}

    def get_top_trusted(self, entity_type: str | None = None, limit: int = 10) -> list[dict]:
        scores = list(self._scores.values())
        if entity_type:
            scores = [s for s in scores if s.entity_type == entity_type]
        scores.sort(key=lambda s: s.overall, reverse=True)
        return [{"entity_id": s.entity_id, "type": s.entity_type, "trust": round(s.overall, 3)} for s in scores[:limit]]
