"""Prometheus Metrics — Request count, latency, AI calls."""
import time
from collections import defaultdict
from threading import Lock


class MetricsCollector:
    def __init__(self):
        self._counters = defaultdict(int)
        self._histograms = defaultdict(list)
        self._lock = Lock()

    def increment(self, name: str, value: int = 1):
        with self._lock:
            self._counters[name] += value

    def observe(self, name: str, value: float):
        with self._lock:
            self._histograms[name].append(value)

    def get_counter(self, name: str) -> int:
        return self._counters.get(name, 0)

    def get_histogram(self, name: str) -> dict:
        values = self._histograms.get(name, [])
        if not values:
            return {"count": 0, "sum": 0, "avg": 0}
        return {"count": len(values), "sum": sum(values), "avg": sum(values) / len(values)}

    def get_all(self) -> dict:
        return {
            "counters": dict(self._counters),
            "histograms": {k: self.get_histogram(k) for k in self._histograms},
        }


metrics = MetricsCollector()
