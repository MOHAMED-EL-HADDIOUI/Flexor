"""Impact Analyzer — Measure knowledge growth, innovation, collaboration, intelligence improvement."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ImpactMetric:
    name: str
    value: float
    trend: str  # improving, stable, declining
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ImpactAnalyzer:
    def __init__(self):
        self._metrics: dict[str, list[ImpactMetric]] = {}

    async def analyze_impact(self, data: dict) -> dict:
        results = {}

        if "knowledge_growth" in data:
            kg = data["knowledge_growth"]
            trend = "improving" if kg > 5 else "declining" if kg < -5 else "stable"
            results["knowledge_growth"] = {"value": round(kg, 2), "trend": trend}

        if "innovation_score" in data:
            inn = data["innovation_score"]
            results["innovation"] = {"value": round(inn, 2), "trend": "improving" if inn > 60 else "stable"}

        if "collaboration_score" in data:
            coll = data["collaboration_score"]
            results["collaboration"] = {"value": round(coll, 2), "trend": "improving" if coll > 70 else "stable"}

        if "intelligence_improvement" in data:
            imp = data["intelligence_improvement"]
            results["intelligence"] = {"value": round(imp, 2), "trend": "improving" if imp > 0 else "stable"}

        overall = sum(r.get("value", 0) for r in results.values()) / max(len(results), 1)
        results["overall_impact"] = round(overall, 2)

        return results

    async def get_trend_analysis(self, metric_name: str, history: list[float]) -> dict:
        if len(history) < 3:
            return {"trend": "insufficient_data"}

        recent = history[-3:]
        older = history[-6:-3] if len(history) >= 6 else history[:3]
        recent_avg = sum(recent) / len(recent)
        older_avg = sum(older) / len(older)

        change = recent_avg - older_avg
        return {
            "current": round(recent_avg, 2),
            "previous": round(older_avg, 2),
            "change": round(change, 2),
            "trend": "improving" if change > 2 else "declining" if change < -2 else "stable",
        }

    def record_metric(self, name: str, value: float):
        if name not in self._metrics:
            self._metrics[name] = []
        trend = "stable"
        if self._metrics[name]:
            last = self._metrics[name][-1].value
            trend = "improving" if value > last else "declining" if value < last else "stable"
        self._metrics[name].append(ImpactMetric(name=name, value=value, trend=trend))

    def get_metrics(self) -> dict:
        return {name: [{"value": m.value, "trend": m.trend} for m in metrics[-5:]] for name, metrics in self._metrics.items()}
