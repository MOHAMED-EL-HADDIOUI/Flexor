"""AI Observability — Requests, latency, throughput, provider health, failures."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AIRequest:
    provider: str
    model: str
    latency_ms: float
    tokens_in: int
    tokens_out: int
    success: bool
    cached: bool = False
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AIObservability:
    def __init__(self):
        self._requests: list[AIRequest] = []
        self._provider_health: dict[str, dict] = {}

    def record_request(self, provider: str, model: str, latency_ms: float, tokens_in: int, tokens_out: int, success: bool, cached: bool = False):
        request = AIRequest(provider=provider, model=model, latency_ms=latency_ms, tokens_in=tokens_in, tokens_out=tokens_out, success=success, cached=cached)
        self._requests.append(request)

        if provider not in self._provider_health:
            self._provider_health[provider] = {"total": 0, "successes": 0, "failures": 0, "total_latency": 0}
        self._provider_health[provider]["total"] += 1
        if success:
            self._provider_health[provider]["successes"] += 1
        else:
            self._provider_health[provider]["failures"] += 1
        self._provider_health[provider]["total_latency"] += latency_ms

    def get_overview(self, hours: int = 24) -> dict:
        cutoff = datetime.now(timezone.utc).timestamp() - hours * 3600
        recent = [r for r in self._requests if r.timestamp.timestamp() > cutoff]

        if not recent:
            return {"total_requests": 0}

        total_tokens = sum(r.tokens_in + r.tokens_out for r in recent)
        cache_hits = len([r for r in recent if r.cached])

        return {
            "total_requests": len(recent),
            "success_rate": round(len([r for r in recent if r.success]) / max(len(recent), 1) * 100, 1),
            "avg_latency_ms": round(sum(r.latency_ms for r in recent) / len(recent), 1),
            "total_tokens": total_tokens,
            "cache_hit_rate": round(cache_hits / max(len(recent), 1) * 100, 1),
        }

    def get_provider_health(self) -> dict:
        result = {}
        for provider, data in self._provider_health.items():
            total = data["total"]
            success_rate = data["successes"] / max(total, 1) * 100
            avg_latency = data["total_latency"] / max(total, 1)
            result[provider] = {
                "total_requests": total,
                "success_rate": round(success_rate, 1),
                "avg_latency_ms": round(avg_latency, 1),
                "status": "healthy" if success_rate > 95 else "degraded" if success_rate > 80 else "down",
            }
        return result

    def get_recent_requests(self, limit: int = 20) -> list[dict]:
        return [{"provider": r.provider, "model": r.model, "latency_ms": r.latency_ms, "success": r.success, "cached": r.cached, "timestamp": r.timestamp.isoformat()} for r in self._requests[-limit:]]


ai_observability = AIObservability()
