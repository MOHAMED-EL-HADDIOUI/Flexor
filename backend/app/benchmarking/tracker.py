"""Benchmark Tracker — Track improvements over time."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Benchmark:
    name: str
    version: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    metrics: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)


class BenchmarkTracker:
    def __init__(self):
        self._benchmarks: dict[str, list[Benchmark]] = {}

    def record(self, name: str, version: str, metrics: dict[str, Any], metadata: dict[str, Any] | None = None):
        if name not in self._benchmarks:
            self._benchmarks[name] = []
        self._benchmarks[name].append(Benchmark(name=name, version=version, metrics=metrics, metadata=metadata or {}))

    def get_history(self, name: str) -> list[dict]:
        benchmarks = self._benchmarks.get(name, [])
        return [{"version": b.version, "timestamp": b.timestamp.isoformat(), "metrics": b.metrics} for b in benchmarks]

    def compare_versions(self, name: str, version_a: str, version_b: str) -> dict:
        benchmarks = self._benchmarks.get(name, [])
        a = next((b for b in benchmarks if b.version == version_a), None)
        b = next((b for b in benchmarks if b.version == version_b), None)
        if not a or not b:
            return {"error": "Version not found"}
        changes = {}
        for metric in set(a.metrics.keys()) | set(b.metrics.keys()):
            val_a = a.metrics.get(metric, 0)
            val_b = b.metrics.get(metric, 0)
            if isinstance(val_a, (int, float)) and isinstance(val_b, (int, float)):
                changes[metric] = {"from": val_a, "to": val_b, "change": round(val_b - val_a, 4)}
        return {"version_a": version_a, "version_b": version_b, "changes": changes}

    def get_trends(self, name: str) -> dict:
        benchmarks = self._benchmarks.get(name, [])
        if len(benchmarks) < 2:
            return {"trend": "insufficient_data"}
        all_metrics = set()
        for b in benchmarks:
            all_metrics.update(b.metrics.keys())
        trends = {}
        for metric in all_metrics:
            values = [(b.timestamp, b.metrics.get(metric)) for b in benchmarks if metric in b.metrics]
            values = [(t, v) for t, v in values if isinstance(v, (int, float))]
            if len(values) >= 2:
                first = values[0][1]
                last = values[-1][1]
                trends[metric] = {"first": first, "last": last, "change": round(last - first, 4), "improving": last > first}
        return {"trends": trends}


benchmark_tracker = BenchmarkTracker()
