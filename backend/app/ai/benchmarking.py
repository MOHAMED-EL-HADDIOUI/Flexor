"""Provider Benchmarking — Compare provider performance."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class BenchmarkResult:
    provider: str
    latency_ms: float
    tokens_per_second: float
    cost_per_1k_tokens: float
    success_rate: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ProviderBenchmarking:
    def __init__(self):
        self._results: list[BenchmarkResult] = []

    def record_benchmark(self, provider: str, latency_ms: float, tokens: int, cost: float, success: bool):
        tps = tokens / max(latency_ms / 1000, 0.001)
        self._results.append(BenchmarkResult(provider=provider, latency_ms=latency_ms, tokens_per_second=tps, cost_per_1k_tokens=cost * 1000 / max(tokens, 1), success_rate=1.0 if success else 0.0))

    def compare_providers(self) -> dict:
        provider_stats = {}
        for r in self._results:
            if r.provider not in provider_stats:
                provider_stats[r.provider] = {"latencies": [], "tps": [], "costs": [], "successes": 0, "total": 0}
            provider_stats[r.provider]["latencies"].append(r.latency_ms)
            provider_stats[r.provider]["tps"].append(r.tokens_per_second)
            provider_stats[r.provider]["costs"].append(r.cost_per_1k_tokens)
            provider_stats[r.provider]["total"] += 1
            if r.success_rate > 0:
                provider_stats[r.provider]["successes"] += 1

        comparison = {}
        for provider, stats in provider_stats.items():
            comparison[provider] = {
                "avg_latency_ms": round(sum(stats["latencies"]) / max(len(stats["latencies"]), 1), 1),
                "avg_tps": round(sum(stats["tps"]) / max(len(stats["tps"]), 1), 1),
                "avg_cost_per_1k": round(sum(stats["costs"]) / max(len(stats["costs"]), 1), 4),
                "success_rate": round(stats["successes"] / max(stats["total"], 1) * 100, 1),
                "total_benchmarks": stats["total"],
            }

        if comparison:
            best_latency = min(comparison.items(), key=lambda x: x[1]["avg_latency_ms"])[0]
            best_cost = min(comparison.items(), key=lambda x: x[1]["avg_cost_per_1k"])[0]
            comparison["_recommendation"] = {"fastest": best_latency, "cheapest": best_cost}

        return comparison

    def get_results(self, provider: str | None = None, limit: int = 20) -> list[dict]:
        results = self._results
        if provider:
            results = [r for r in results if r.provider == provider]
        return [{"provider": r.provider, "latency_ms": r.latency_ms, "tps": round(r.tokens_per_second, 1), "cost": round(r.cost_per_1k_tokens, 4)} for r in results[-limit:]]


benchmarking = ProviderBenchmarking()
