"""Benchmark Center — Throughput, latency, token efficiency, cost per workflow."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class BenchmarkCenter:
    def __init__(self):
        self._benchmarks: list[dict] = []
        self._metrics: dict[str, list[float]] = {}

    async def run_benchmark(self, name: str, config: dict) -> dict:
        self._benchmarks.append({
            "name": name,
            "config": config,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": "completed",
        })
        return {"benchmark_id": f"bench_{len(self._benchmarks)}", "name": name, "status": "completed"}

    def record_metric(self, name: str, value: float):
        if name not in self._metrics:
            self._metrics[name] = []
        self._metrics[name].append(value)

    def get_performance_summary(self) -> dict:
        summary = {}
        for name, values in self._metrics.items():
            if values:
                summary[name] = {
                    "current": round(values[-1], 2),
                    "avg": round(sum(values) / len(values), 2),
                    "min": round(min(values), 2),
                    "max": round(max(values), 2),
                }
        return summary

    def get_optimization_recommendations(self) -> list[dict]:
        recs = []
        for name, values in self._metrics.items():
            if len(values) >= 10:
                recent = values[-5:]
                avg = sum(recent) / len(recent)
                if name == "latency" and avg > 2000:
                    recs.append({"metric": name, "recommendation": "High latency — optimize or cache", "priority": "high"})
                elif name == "cost" and avg > 0.1:
                    recs.append({"metric": name, "recommendation": "High cost — optimize model routing", "priority": "medium"})
        return recs

    def get_benchmarks(self) -> list[dict]:
        return self._benchmarks[-20:]
