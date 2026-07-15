"""Intelligence Integrity Engine — Protect knowledge, model, decision integrity."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class IntegrityCheck:
    id: str
    check_type: str
    status: str  # passed, failed
    details: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceIntegrityEngine:
    def __init__(self):
        self._checks: list[IntegrityCheck] = []
        self._counter = 0

    async def verify_knowledge_integrity(self, knowledge: dict) -> dict:
        self._counter += 1
        issues = []
        if not knowledge.get("source"):
            issues.append("Missing source attribution")
        if knowledge.get("confidence", 0) < 0.3:
            issues.append("Low confidence score")

        status = "passed" if not issues else "failed"
        check = IntegrityCheck(id=f"check_{self._counter}", check_type="knowledge_integrity", status=status, details=str(issues))
        self._checks.append(check)

        return {"status": status, "issues": issues}

    async def verify_model_integrity(self, model_data: dict) -> dict:
        self._counter += 1
        issues = []
        if model_data.get("accuracy", 0) < 0.5:
            issues.append("Model accuracy below threshold")
        if model_data.get("drift_score", 0) > 0.3:
            issues.append("Model drift detected")

        status = "passed" if not issues else "failed"
        check = IntegrityCheck(id=f"check_{self._counter}", check_type="model_integrity", status=status, details=str(issues))
        self._checks.append(check)

        return {"status": status, "issues": issues}

    async def verify_decision_integrity(self, decision: dict) -> dict:
        self._counter += 1
        issues = []
        if not decision.get("explanation"):
            issues.append("Decision lacks explanation")
        if decision.get("bias_score", 0) > 0.3:
            issues.append("Potential bias detected")

        status = "passed" if not issues else "failed"
        check = IntegrityCheck(id=f"check_{self._counter}", check_type="decision_integrity", status=status, details=str(issues))
        self._checks.append(check)

        return {"status": status, "issues": issues}

    def get_checks(self) -> list[dict]:
        return [{"id": c.id, "type": c.check_type, "status": c.status, "details": c.details} for c in self._checks[-20:]]
