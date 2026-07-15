"""Prometheus Metrics — Request count, latency, AI usage tracking."""
import time
from collections import defaultdict
from threading import Lock


class MetricsCollector:
    def __init__(self):
        self._counters = defaultdict(int)
        self._histograms = defaultdict(list)
        self._gauges = {}
        self._lock = Lock()

    def inc(self, name: str, value: int = 1):
        with self._lock:
            self._counters[name] += value

    def observe(self, name: str, value: float):
        with self._lock:
            self._histograms[name].append(value)
            if len(self._histograms[name]) > 10000:
                self._histograms[name] = self._histograms[name][-10000:]

    def gauge(self, name: str, value: float):
        with self._lock:
            self._gauges[name] = value

    def get_counter(self, name: str) -> int:
        return self._counters.get(name, 0)

    def get_histogram(self, name: str) -> dict:
        values = self._histograms.get(name, [])
        if not values:
            return {"count": 0, "sum": 0, "avg": 0, "p50": 0, "p95": 0, "p99": 0}
        sorted_vals = sorted(values)
        return {
            "count": len(values),
            "sum": round(sum(values), 2),
            "avg": round(sum(values) / len(values), 2),
            "p50": round(sorted_vals[len(sorted_vals) // 2], 2),
            "p95": round(sorted_vals[int(len(sorted_vals) * 0.95)], 2),
            "p99": round(sorted_vals[int(len(sorted_vals) * 0.99)], 2),
        }

    def get_gauge(self, name: str) -> float:
        return self._gauges.get(name, 0)

    def get_all(self) -> dict:
        return {
            "counters": dict(self._counters),
            "gauges": dict(self._gauges),
            "histograms": {k: self.get_histogram(k) for k in self._histograms},
        }


metrics = MetricsCollector()
