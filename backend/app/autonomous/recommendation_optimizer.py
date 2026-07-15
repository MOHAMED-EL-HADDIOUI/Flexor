"""Recommendation Optimizer — Improve recommendation algorithms."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class RecommendationMetric:
    name: str
    value: float
    target: float
    status: str = "unknown"


class RecommendationOptimizer:
    def __init__(self):
        self._metrics: dict[str, RecommendationMetric] = {}
        self._experiments: list[dict] = []

    def track_metric(self, name: str, value: float, target: float):
        status = "meeting" if value >= target else "below"
        self._metrics[name] = RecommendationMetric(name=name, value=value, target=target, status=status)

    def get_metrics(self) -> list[dict]:
        return [{"name": m.name, "value": m.value, "target": m.target, "status": m.status} for m in self._metrics.values()]

    def identify_underperforming(self) -> list[dict]:
        return [{"name": m.name, "value": m.value, "gap": m.target - m.value} for m in self._metrics.values() if m.status == "below"]

    def suggest_improvements(self) -> list[dict]:
        suggestions = []
        for m in self._metrics.values():
            if m.status == "below":
                gap = m.target - m.value
                if gap > 20:
                    suggestions.append({"metric": m.name, "priority": "high", "suggestion": f"Significant gap ({gap:.1f}) — consider algorithm change"})
                elif gap > 10:
                    suggestions.append({"metric": m.name, "priority": "medium", "suggestion": f"Moderate gap ({gap:.1f}) — tune parameters"})
                else:
                    suggestions.append({"metric": m.name, "priority": "low", "suggestion": f"Small gap ({gap:.1f}) — minor adjustment"})
        return suggestions

    def record_experiment(self, name: str, variant_a: dict, variant_b: dict, winner: str):
        self._experiments.append({
            "name": name,
            "variant_a": variant_a,
            "variant_b": variant_b,
            "winner": winner,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

    def get_experiment_history(self) -> list[dict]:
        return self._experiments
