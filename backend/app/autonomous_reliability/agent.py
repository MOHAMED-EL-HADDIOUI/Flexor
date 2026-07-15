"""Reliability Agent — Monitor services, agents, workflows."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ServiceHealth:
    service_id: str
    status: str  # healthy, degraded, down
    latency_ms: float = 0
    error_rate: float = 0
    last_checked: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ReliabilityAgent:
    def __init__(self):
        self._services: dict[str, ServiceHealth] = {}
        self._incidents: list[dict] = []
        self._counter = 0

    async def check_service(self, service_id: str, metrics: dict) -> dict:
        latency = metrics.get("latency_ms", 0)
        error_rate = metrics.get("error_rate", 0)

        status = "healthy"
        if latency > 1000 or error_rate > 0.1:
            status = "degraded"
        if latency > 5000 or error_rate > 0.5:
            status = "down"

        self._services[service_id] = ServiceHealth(
            service_id=service_id,
            status=status,
            latency_ms=latency,
            error_rate=error_rate,
        )

        if status != "healthy":
            self._counter += 1
            self._incidents.append({
                "id": f"inc_{self._counter}",
                "service": service_id,
                "status": status,
                "latency": latency,
                "error_rate": error_rate,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })

        return {"service_id": service_id, "status": status, "latency_ms": latency, "error_rate": error_rate}

    async def monitor_all(self) -> dict:
        healthy = len([s for s in self._services.values() if s.status == "healthy"])
        degraded = len([s for s in self._services.values() if s.status == "degraded"])
        down = len([s for s in self._services.values() if s.status == "down"])

        return {
            "total_services": len(self._services),
            "healthy": healthy,
            "degraded": degraded,
            "down": down,
            "overall_status": "healthy" if down == 0 and degraded == 0 else "degraded" if down == 0 else "critical",
        }

    def get_services(self) -> list[dict]:
        return [{"id": s.service_id, "status": s.status, "latency": s.latency_ms, "error_rate": s.error_rate} for s in self._services.values()]

    def get_incidents(self, limit: int = 20) -> list[dict]:
        return self._incidents[-limit:]
