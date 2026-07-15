"""Provider Health Monitoring — Track provider status and performance."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ProviderHealth:
    provider: str
    status: str  # healthy, degraded, down
    latency_ms: float = 0
    error_rate: float = 0
    last_check: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ProviderHealthMonitor:
    def __init__(self):
        self._health: dict[str, ProviderHealth] = {}
        self._history: list[dict] = []

    async def check_health(self, provider: str, latency_ms: float, success: bool) -> dict:
        error_count = self._health.get(provider, ProviderHealth(provider=provider, status="healthy")).error_rate * 100
        if not success:
            error_count += 1

        status = "healthy"
        if latency_ms > 5000 or error_count > 10:
            status = "degraded"
        if latency_ms > 30000 or error_count > 50:
            status = "down"

        self._health[provider] = ProviderHealth(provider=provider, status=status, latency_ms=latency_ms, error_rate=error_count / 100)
        self._history.append({"provider": provider, "status": status, "latency_ms": latency_ms, "timestamp": datetime.now(timezone.utc).isoformat()})

        return {"provider": provider, "status": status, "latency_ms": latency_ms}

    def get_health(self) -> dict:
        return {p: {"status": h.status, "latency_ms": h.latency_ms, "error_rate": round(h.error_rate * 100, 1)} for p, h in self._health.items()}

    def get_unhealthy_providers(self) -> list[str]:
        return [p for p, h in self._health.items() if h.status != "healthy"]


health_monitor = ProviderHealthMonitor()
