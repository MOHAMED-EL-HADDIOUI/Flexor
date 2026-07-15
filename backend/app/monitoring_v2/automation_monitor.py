"""Automation Monitor V2 — Track execution success, failures, AI costs, resource usage."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ExecutionRecord:
    workflow_id: str
    status: str
    duration_ms: float
    ai_cost: float
    retries: int = 0
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AutomationMonitorV2:
    def __init__(self):
        self._records: list[ExecutionRecord] = []
        self._alerts: list[dict] = []

    def record_execution(self, workflow_id: str, success: bool, duration_ms: float, ai_cost: float = 0, retries: int = 0):
        record = ExecutionRecord(
            workflow_id=workflow_id,
            status="success" if success else "failed",
            duration_ms=duration_ms,
            ai_cost=ai_cost,
            retries=retries,
        )
        self._records.append(record)

        if not success and retries > 2:
            self._alerts.append({
                "type": "workflow_failure",
                "workflow_id": workflow_id,
                "retries": retries,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })

    def get_workflow_stats(self, workflow_id: str) -> dict:
        records = [r for r in self._records if r.workflow_id == workflow_id]
        if not records:
            return {"workflow_id": workflow_id, "executions": 0}

        total = len(records)
        successes = len([r for r in records if r.status == "success"])
        avg_duration = sum(r.duration_ms for r in records) / total
        total_cost = sum(r.ai_cost for r in records)

        return {
            "workflow_id": workflow_id,
            "total_executions": total,
            "success_rate": round(successes / total * 100, 1),
            "avg_duration_ms": round(avg_duration, 1),
            "total_cost": round(total_cost, 4),
        }

    def get_overall_stats(self) -> dict:
        total = len(self._records)
        successes = len([r for r in self._records if r.status == "success"])
        return {
            "total_executions": total,
            "success_rate": round(successes / max(total, 1) * 100, 1),
            "total_cost": round(sum(r.ai_cost for r in self._records), 4),
            "alerts": len(self._alerts),
        }

    def get_alerts(self, limit: int = 20) -> list[dict]:
        return self._alerts[-limit:]
