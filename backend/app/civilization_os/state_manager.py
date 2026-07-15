"""Civilization State Manager — Track ecosystem health, intelligence growth, innovation, stability."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class HealthMetric:
    name: str
    value: float
    status: str  # healthy, warning, critical
    trend: str  # improving, stable, declining


class CivilizationStateManager:
    def __init__(self):
        self._metrics: dict[str, list[HealthMetric]] = {}
        self._history: list[dict] = []

    async def track_health(self, metrics: dict) -> dict:
        health_metrics = []

        for name, value in metrics.items():
            if isinstance(value, (int, float)):
                status = "healthy" if value > 70 else "warning" if value > 40 else "critical"
                health_metrics.append(HealthMetric(name=name, value=value, status=status, trend="stable"))

        overall_status = "healthy" if all(m.status == "healthy" for m in health_metrics) else "warning" if any(m.status == "critical" for m in health_metrics) else "degraded"

        self._history.append({
            "metrics": {m.name: m.value for m in health_metrics},
            "overall_status": overall_status,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {
            "overall_status": overall_status,
            "metrics": [{"name": m.name, "value": m.value, "status": m.status} for m in health_metrics],
        }

    async def get_trend(self, metric_name: str, days: int = 30) -> dict:
        recent = self._history[-days:]
        if not recent:
            return {"metric": metric_name, "trend": "insufficient_data"}

        values = [h["metrics"].get(metric_name, 0) for h in recent if metric_name in h.get("metrics", {})]
        if len(values) < 2:
            return {"metric": metric_name, "trend": "insufficient_data"}

        avg_recent = sum(values[-5:]) / min(len(values), 5)
        avg_older = sum(values[:5]) / min(len(values), 5)

        return {
            "metric": metric_name,
            "recent_avg": round(avg_recent, 2),
            "older_avg": round(avg_older, 2),
            "trend": "improving" if avg_recent > avg_older + 2 else "declining" if avg_recent < avg_older - 2 else "stable",
        }

    def get_history(self, limit: int = 20) -> list[dict]:
        return self._history[-limit:]

    def get_metrics_summary(self) -> dict:
        if not self._history:
            return {"status": "no_data"}
        latest = self._history[-1]
        return {"overall_status": latest["overall_status"], "metric_count": len(latest.get("metrics", {}))}
