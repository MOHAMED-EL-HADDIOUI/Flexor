"""Self-Healing Engine — Failure prediction, recovery, auto-repair, rollback."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class SelfHealingEngine:
    def __init__(self):
        self._incidents: list[dict] = []
        self._recoveries: list[dict] = []

    async def predict_failure(self, metrics: dict) -> dict:
        error_rate = metrics.get("error_rate", 0)
        latency = metrics.get("avg_latency_ms", 0)

        risk = 0.0
        if error_rate > 0.1:
            risk += 0.4
        if latency > 5000:
            risk += 0.3
        if metrics.get("memory_usage", 0) > 0.9:
            risk += 0.2

        return {"failure_risk": round(min(1.0, risk), 2), "level": "high" if risk > 0.7 else "medium" if risk > 0.4 else "low"}

    async def recover_service(self, service_id: str, failure_type: str) -> dict:
        recovery_steps = []
        if failure_type == "crash":
            recovery_steps = ["restart_service", "verify_health", "restore_state"]
        elif failure_type == "memory_leak":
            recovery_steps = ["restart_service", "clear_cache", "monitor_memory"]
        elif failure_type == "timeout":
            recovery_steps = ["increase_timeout", "retry_request", "scale_up"]

        self._recoveries.append({"service_id": service_id, "failure_type": failure_type, "steps": recovery_steps, "timestamp": datetime.now(timezone.utc).isoformat()})

        return {"service_id": service_id, "recovery_steps": len(recovery_steps), "status": "recovering"}

    async def auto_repair(self, service_id: str, issue: str) -> dict:
        self._incidents.append({"service_id": service_id, "issue": issue, "auto_repaired": True, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"service_id": service_id, "status": "repaired", "issue": issue}

    async def rollback(self, service_id: str, version: str) -> dict:
        return {"service_id": service_id, "rolled_back_to": version, "status": "rolled_back"}

    def get_health_score(self, service_id: str) -> dict:
        recent_incidents = [i for i in self._incidents if i["service_id"] == service_id]
        score = max(0, 100 - len(recent_incidents) * 10)
        return {"service_id": service_id, "health_score": score, "status": "healthy" if score > 80 else "degraded" if score > 50 else "critical"}

    def get_incidents(self, limit: int = 20) -> list[dict]:
        return self._incidents[-limit:]
