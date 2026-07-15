"""AI Observatory — Track every AI interaction."""
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AIInteraction:
    id: str = ""
    prompt_version: str = ""
    provider: str = ""
    model: str = ""
    latency_ms: float = 0
    cost_usd: float = 0
    tokens_in: int = 0
    tokens_out: int = 0
    success: bool = True
    fallback_used: bool = False
    quality_score: float = 0
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    metadata: dict[str, Any] = field(default_factory=dict)


class AIObserver:
    def __init__(self):
        self._interactions: list[AIInteraction] = []
        self._max_history = 10000

    def record(self, interaction: AIInteraction):
        self._interactions.append(interaction)
        if len(self._interactions) > self._max_history:
            self._interactions = self._interactions[-self._max_history:]

    def get_metrics(self, provider: str | None = None, hours: int = 24) -> dict:
        cutoff = datetime.now(timezone.utc).timestamp() - hours * 3600
        interactions = [i for i in self._interactions if i.timestamp.timestamp() > cutoff]
        if provider:
            interactions = [i for i in interactions if i.provider == provider]

        if not interactions:
            return {"total": 0}

        latencies = [i.latency_ms for i in interactions]
        successes = [i for i in interactions if i.success]
        costs = [i.cost_usd for i in interactions]

        return {
            "total": len(interactions),
            "success_rate": round(len(successes) / len(interactions) * 100, 1),
            "avg_latency_ms": round(sum(latencies) / len(latencies), 1),
            "p95_latency_ms": round(sorted(latencies)[int(len(latencies) * 0.95)] if len(latencies) > 1 else latencies[0], 1),
            "total_cost_usd": round(sum(costs), 4),
            "avg_cost_usd": round(sum(costs) / len(costs), 6),
            "fallback_rate": round(len([i for i in interactions if i.fallback_used]) / len(interactions) * 100, 1),
        }

    def compare_providers(self, hours: int = 24) -> dict:
        providers = set(i.provider for i in self._interactions)
        return {p: self.get_metrics(p, hours) for p in providers}

    def get_recent(self, limit: int = 50) -> list[dict]:
        return [
            {"provider": i.provider, "model": i.model, "latency_ms": i.latency_ms, "success": i.success, "timestamp": i.timestamp.isoformat()}
            for i in self._interactions[-limit:]
        ]


ai_observer = AIObserver()
