"""Reputation Engine — Track AI reliability, human expertise, organizational trust."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ReputationScore:
    entity_id: str
    entity_type: str
    reliability: float = 0.5
    expertise: float = 0.5
    trust: float = 0.5
    overall: float = 0.5


class ReputationEngine:
    def __init__(self):
        self._scores: dict[str, ReputationScore] = {}

    def calculate_reputation(self, entity_id: str, entity_type: str, metrics: dict) -> dict:
        reliability = metrics.get("reliability", 0.5)
        expertise = metrics.get("expertise", 0.5)
        trust = metrics.get("trust", 0.5)
        overall = reliability * 0.4 + expertise * 0.3 + trust * 0.3

        score = ReputationScore(entity_id=entity_id, entity_type=entity_type, reliability=reliability, expertise=expertise, trust=trust, overall=overall)
        self._scores[entity_id] = score

        return {
            "entity_id": entity_id,
            "overall": round(overall, 3),
            "reliability": round(reliability, 3),
            "expertise": round(expertise, 3),
            "trust": round(trust, 3),
            "level": "excellent" if overall > 0.8 else "good" if overall > 0.6 else "needs_improvement",
        }

    def get_reputation(self, entity_id: str) -> dict | None:
        score = self._scores.get(entity_id)
        if not score:
            return None
        return {"entity_id": score.entity_id, "overall": round(score.overall, 3), "level": "excellent" if score.overall > 0.8 else "good" if score.overall > 0.6 else "needs_improvement"}

    def get_top_entities(self, entity_type: str | None = None, limit: int = 10) -> list[dict]:
        scores = list(self._scores.values())
        if entity_type:
            scores = [s for s in scores if s.entity_type == entity_type]
        scores.sort(key=lambda s: s.overall, reverse=True)
        return [{"entity_id": s.entity_id, "type": s.entity_type, "overall": round(s.overall, 3)} for s in scores[:limit]]

    def get_stats(self) -> dict:
        types = {}
        for s in self._scores.values():
            types[s.entity_type] = types.get(s.entity_type, 0) + 1
        return {"total_entities": len(self._scores), "by_type": types}
