"""Optimization Engine — Automatically optimize algorithms."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class OptimizationHypothesis:
    id: str
    description: str
    target_metric: str
    current_value: float
    proposed_change: str
    expected_improvement: float
    status: str = "proposed"  # proposed, testing, validated, rejected
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    results: dict[str, Any] = field(default_factory=dict)


class OptimizationEngine:
    def __init__(self):
        self._hypotheses: list[OptimizationHypothesis] = []
        self._history: list[dict] = []

    def propose(self, description: str, target_metric: str, current_value: float, proposed_change: str, expected_improvement: float) -> OptimizationHypothesis:
        hypothesis = OptimizationHypothesis(
            id=f"opt_{len(self._hypotheses) + 1}",
            description=description,
            target_metric=target_metric,
            current_value=current_value,
            proposed_change=proposed_change,
            expected_improvement=expected_improvement,
        )
        self._hypotheses.append(hypothesis)
        return hypothesis

    def update_status(self, hypothesis_id: str, status: str, results: dict | None = None):
        for h in self._hypotheses:
            if h.id == hypothesis_id:
                h.status = status
                if results:
                    h.results = results
                break

    def get_active(self) -> list[dict]:
        return [
            {"id": h.id, "description": h.description, "metric": h.target_metric, "status": h.status, "expected": h.expected_improvement}
            for h in self._hypotheses if h.status in ("proposed", "testing")
        ]

    def get_results(self) -> list[dict]:
        return [
            {"id": h.id, "description": h.description, "status": h.status, "results": h.results}
            for h in self._hypotheses if h.status in ("validated", "rejected")
        ]

    def record_improvement(self, metric: str, old_value: float, new_value: float, change: str):
        self._history.append({
            "metric": metric,
            "old_value": old_value,
            "new_value": new_value,
            "improvement": new_value - old_value,
            "change": change,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

    def get_improvement_history(self) -> list[dict]:
        return self._history


optimization_engine = OptimizationEngine()
