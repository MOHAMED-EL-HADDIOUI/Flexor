"""Reliability Platform — Circuit breaker, dead letter queue, retry, bulkheads, metrics."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class ReliabilityPlatform:
    def __init__(self):
        self._circuit_breakers: dict[str, dict] = {}
        self._dead_letter_queue: list[dict] = []
        self._metrics: dict[str, dict] = {}

    def circuit_breaker(self, name: str, failure_threshold: int = 5) -> dict:
        if name not in self._circuit_breakers:
            self._circuit_breakers[name] = {"state": "closed", "failures": 0, "threshold": failure_threshold, "last_failure": None}
        return self._circuit_breakers[name]

    def record_failure(self, name: str):
        cb = self._circuit_breakers.get(name)
        if cb:
            cb["failures"] += 1
            cb["last_failure"] = datetime.now(timezone.utc).isoformat()
            if cb["failures"] >= cb["threshold"]:
                cb["state"] = "open"

    def record_success(self, name: str):
        cb = self._circuit_breakers.get(name)
        if cb:
            cb["failures"] = 0
            cb["state"] = "closed"

    def is_circuit_open(self, name: str) -> bool:
        cb = self._circuit_breakers.get(name)
        return cb["state"] == "open" if cb else False

    def add_to_dead_letter(self, message: dict):
        self._dead_letter_queue.append({**message, "timestamp": datetime.now(timezone.utc).isoformat()})

    def get_dead_letter_queue(self, limit: int = 20) -> list[dict]:
        return self._dead_letter_queue[-limit:]

    def record_metric(self, name: str, value: float):
        if name not in self._metrics:
            self._metrics[name] = {"count": 0, "sum": 0, "min": float("inf"), "max": float("-inf")}
        self._metrics[name]["count"] += 1
        self._metrics[name]["sum"] += value
        self._metrics[name]["min"] = min(self._metrics[name]["min"], value)
        self._metrics[name]["max"] = max(self._metrics[name]["max"], value)

    def get_metrics(self) -> dict:
        result = {}
        for name, data in self._metrics.items():
            result[name] = {
                "count": data["count"],
                "avg": round(data["sum"] / max(data["count"], 1), 2),
                "min": data["min"],
                "max": data["max"],
            }
        return result

    def get_health(self) -> dict:
        open_circuits = len([cb for cb in self._circuit_breakers.values() if cb["state"] == "open"])
        return {
            "status": "healthy" if open_circuits == 0 else "degraded",
            "circuit_breakers": len(self._circuit_breakers),
            "open_circuits": open_circuits,
            "dead_letter_queue_size": len(self._dead_letter_queue),
        }


reliability_platform = ReliabilityPlatform()
