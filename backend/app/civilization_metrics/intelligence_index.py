"""Intelligence Index — Measure collective intelligence, innovation rate, knowledge growth."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class IntelligenceMetric:
    name: str
    value: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceIndex:
    def __init__(self):
        self._metrics: dict[str, list[IntelligenceMetric]] = {}

    def record_metric(self, name: str, value: float):
        if name not in self._metrics:
            self._metrics[name] = []
        self._metrics[name].append(IntelligenceMetric(name=name, value=value))

    async def calculate_index(self) -> dict:
        index_components = {}
        for name, metrics in self._metrics.items():
            if metrics:
                latest = metrics[-1].value
                index_components[name] = round(latest, 2)

        overall = sum(index_components.values()) / max(len(index_components), 1)

        return {
            "overall_index": round(overall, 2),
            "components": index_components,
            "grade": "A" if overall > 80 else "B" if overall > 60 else "C" if overall > 40 else "D",
        }

    async def get_trend(self, metric_name: str) -> dict:
        metrics = self._metrics.get(metric_name, [])
        if len(metrics) < 2:
            return {"metric": metric_name, "trend": "insufficient_data"}

        recent = [m.value for m in metrics[-5:]]
        older = [m.value for m in metrics[-10:-5]] if len(metrics) >= 10 else [m.value for m in metrics[:5]]
        recent_avg = sum(recent) / len(recent)
        older_avg = sum(older) / len(older)

        return {
            "metric": metric_name,
            "recent_avg": round(recent_avg, 2),
            "older_avg": round(older_avg, 2),
            "trend": "improving" if recent_avg > older_avg + 2 else "declining" if recent_avg < older_avg - 2 else "stable",
        }

    def get_metrics(self) -> dict:
        return {name: round(metrics[-1].value, 2) if metrics else 0 for name, metrics in self._metrics.items()}
