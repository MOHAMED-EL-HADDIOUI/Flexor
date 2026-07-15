"""Model Governance — Track model approvals, risks, evaluations."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ModelRecord:
    id: str
    name: str
    version: str
    status: str = "pending"  # pending, approved, rejected, retired
    risk_level: str = "low"
    evaluations: list[dict] = field(default_factory=list)
    approvals: list[dict] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ModelGovernance:
    def __init__(self):
        self._models: dict[str, ModelRecord] = {}
        self._counter = 0

    def register_model(self, name: str, version: str, risk_level: str = "low") -> ModelRecord:
        self._counter += 1
        record = ModelRecord(id=f"model_{self._counter}", name=name, version=version, risk_level=risk_level)
        self._models[record.id] = record
        return record

    def approve_model(self, model_id: str, approver: str, notes: str = ""):
        model = self._models.get(model_id)
        if model:
            model.status = "approved"
            model.approvals.append({"approver": approver, "notes": notes, "timestamp": datetime.now(timezone.utc).isoformat()})

    def reject_model(self, model_id: str, reason: str):
        model = self._models.get(model_id)
        if model:
            model.status = "rejected"

    def evaluate_model(self, model_id: str, metrics: dict):
        model = self._models.get(model_id)
        if model:
            model.evaluations.append({**metrics, "timestamp": datetime.now(timezone.utc).isoformat()})

    def get_pending(self) -> list[dict]:
        return [{"id": m.id, "name": m.name, "version": m.version, "risk": m.risk_level} for m in self._models.values() if m.status == "pending"]

    def get_approved(self) -> list[dict]:
        return [{"id": m.id, "name": m.name, "version": m.version} for m in self._models.values() if m.status == "approved"]

    def get_risk_report(self) -> dict:
        risks = {"low": 0, "medium": 0, "high": 0}
        for m in self._models.values():
            risks[m.risk_level] = risks.get(m.risk_level, 0) + 1
        return {"total_models": len(self._models), "by_risk": risks}
