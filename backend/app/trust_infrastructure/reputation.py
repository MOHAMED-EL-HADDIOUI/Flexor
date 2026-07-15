"""Reputation Evolution Engine — Update trust scores, reliability, contribution history."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ReputationRecord:
    entity_id: str
    trust_score: float = 0.5
    reliability: float = 0.5
    contributions: int = 0
    last_updated: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ReputationEvolutionEngine:
    def __init__(self):
        self._records: dict[str, ReputationRecord] = {}

    def get_or_create(self, entity_id: str) -> ReputationRecord:
        if entity_id not in self._records:
            self._records[entity_id] = ReputationRecord(entity_id=entity_id)
        return self._records[entity_id]

    async def update_reputation(self, entity_id: str, trust_delta: float, reliability_delta: float):
        record = self.get_or_create(entity_id)
        record.trust_score = max(0, min(1, record.trust_score + trust_delta))
        record.reliability = max(0, min(1, record.reliability + reliability_delta))
        record.contributions += 1
        record.last_updated = datetime.now(timezone.utc)

    async def get_reputation(self, entity_id: str) -> dict:
        record = self.get_or_create(entity_id)
        overall = record.trust_score * 0.5 + record.reliability * 0.5
        return {
            "entity_id": entity_id,
            "trust_score": round(record.trust_score, 3),
            "reliability": round(record.reliability, 3),
            "overall": round(overall, 3),
            "contributions": record.contributions,
            "level": "excellent" if overall > 0.8 else "good" if overall > 0.6 else "needs_improvement",
        }

    def get_top_entities(self, limit: int = 10) -> list[dict]:
        sorted_records = sorted(self._records.values(), key=lambda r: r.trust_score * 0.5 + r.reliability * 0.5, reverse=True)
        return [{"entity_id": r.entity_id, "trust": round(r.trust_score, 3), "reliability": round(r.reliability, 3)} for r in sorted_records[:limit]]

    def get_stats(self) -> dict:
        return {"total_entities": len(self._records)}
