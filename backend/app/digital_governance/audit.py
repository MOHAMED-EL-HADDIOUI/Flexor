"""Decision Audit System — Track decisions, reasoning, outcomes."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class DecisionRecord:
    id: str
    decision_type: str
    description: str
    reasoning: str
    outcome: dict
    confidence: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DecisionAuditSystem:
    def __init__(self):
        self._decisions: list[DecisionRecord] = []
        self._counter = 0

    async def record_decision(self, decision_type: str, description: str, reasoning: str, outcome: dict, confidence: float) -> dict:
        self._counter += 1
        record = DecisionRecord(
            id=f"dec_{self._counter}",
            decision_type=decision_type,
            description=description,
            reasoning=reasoning,
            outcome=outcome,
            confidence=confidence,
        )
        self._decisions.append(record)
        return {"decision_id": record.id, "type": decision_type, "confidence": confidence}

    async def analyze_decisions(self, period_days: int = 30) -> dict:
        cutoff = datetime.now(timezone.utc).timestamp() - period_days * 86400
        recent = [d for d in self._decisions if d.timestamp.timestamp() > cutoff]

        if not recent:
            return {"period_days": period_days, "total_decisions": 0}

        avg_confidence = sum(d.confidence for d in recent) / len(recent)
        types = {}
        for d in recent:
            types[d.decision_type] = types.get(d.decision_type, 0) + 1

        return {
            "period_days": period_days,
            "total_decisions": len(recent),
            "avg_confidence": round(avg_confidence, 3),
            "by_type": types,
        }

    def get_decisions(self, limit: int = 20) -> list[dict]:
        return [{"id": d.id, "type": d.decision_type, "description": d.description, "confidence": d.confidence} for d in self._decisions[-limit:]]
