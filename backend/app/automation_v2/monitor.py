"""Automation Monitor — Track execution success, failures, costs."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class AutomationMonitor:
    def __init__(self):
        self._metrics: dict[str, dict] = {}

    def record_execution(self, workflow_id: str, success: bool, duration_ms: float, ai_cost: float = 0):
        if workflow_id not in self._metrics:
            self._metrics[workflow_id] = {"total": 0, "success": 0, "failed": 0, "total_duration": 0, "total_cost": 0}
        self._metrics[workflow_id]["total"] += 1
        if success:
            self._metrics[workflow_id]["success"] += 1
        else:
            self._metrics[workflow_id]["failed"] += 1
        self._metrics[workflow_id]["total_duration"] += duration_ms
        self._metrics[workflow_id]["total_cost"] += ai_cost

    def get_workflow_health(self, workflow_id: str) -> dict:
        metrics = self._metrics.get(workflow_id, {})
        total = metrics.get("total", 0)
        success = metrics.get("success", 0)
        return {
            "workflow_id": workflow_id,
            "total_executions": total,
            "success_rate": round(success / max(total, 1) * 100, 1),
            "avg_duration_ms": round(metrics.get("total_duration", 0) / max(total, 1), 1),
            "total_cost": round(metrics.get("total_cost", 0), 4),
        }

    def get_overall_health(self) -> dict:
        total_executions = sum(m.get("total", 0) for m in self._metrics.values())
        total_success = sum(m.get("success", 0) for m in self._metrics.values())
        total_cost = sum(m.get("total_cost", 0) for m in self._metrics.values())
        return {
            "total_workflows": len(self._metrics),
            "total_executions": total_executions,
            "overall_success_rate": round(total_success / max(total_executions, 1) * 100, 1),
            "total_cost": round(total_cost, 4),
        }


automation_monitor = AutomationMonitor()
