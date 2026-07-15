"""Twin Health Monitor — Monitor cognitive growth, stagnation, engagement."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class HealthMetric:
    name: str
    value: float
    status: str  # healthy, warning, critical
    trend: str  # improving, stable, declining


class TwinHealthMonitor:
    def __init__(self):
        self._health_data: dict[str, list[HealthMetric]] = {}

    async def monitor_health(self, user_id: str, metrics: dict) -> dict:
        health_metrics = []

        growth = metrics.get("growth_rate", 0)
        if growth > 2:
            health_metrics.append(HealthMetric(name="cognitive_growth", value=growth, status="healthy", trend="improving"))
        elif growth > 0:
            health_metrics.append(HealthMetric(name="cognitive_growth", value=growth, status="healthy", trend="stable"))
        else:
            health_metrics.append(HealthMetric(name="cognitive_growth", value=growth, status="warning", trend="declining"))

        velocity = metrics.get("improvement_velocity", 0)
        if velocity > 5:
            health_metrics.append(HealthMetric(name="improvement_velocity", value=velocity, status="healthy", trend="improving"))
        elif velocity > 0:
            health_metrics.append(HealthMetric(name="improvement_velocity", value=velocity, status="healthy", trend="stable"))
        else:
            health_metrics.append(HealthMetric(name="improvement_velocity", value=velocity, status="critical", trend="declining"))

        engagement = metrics.get("engagement_score", 50)
        if engagement > 70:
            health_metrics.append(HealthMetric(name="engagement", value=engagement, status="healthy", trend="stable"))
        elif engagement > 40:
            health_metrics.append(HealthMetric(name="engagement", value=engagement, status="warning", trend="stable"))
        else:
            health_metrics.append(HealthMetric(name="engagement", value=engagement, status="critical", trend="declining"))

        streak = metrics.get("streak_days", 0)
        if streak > 7:
            health_metrics.append(HealthMetric(name="consistency", value=streak, status="healthy", trend="improving"))
        elif streak > 3:
            health_metrics.append(HealthMetric(name="consistency", value=streak, status="healthy", trend="stable"))
        else:
            health_metrics.append(HealthMetric(name="consistency", value=streak, status="warning", trend="declining"))

        if user_id not in self._health_data:
            self._health_data[user_id] = []
        self._health_data[user_id].extend(health_metrics)

        critical_count = len([m for m in health_metrics if m.status == "critical"])
        warning_count = len([m for m in health_metrics if m.status == "warning"])

        overall_status = "critical" if critical_count > 0 else "warning" if warning_count > 1 else "healthy"

        return {
            "user_id": user_id,
            "overall_status": overall_status,
            "metrics": [{"name": m.name, "value": m.value, "status": m.status, "trend": m.trend} for m in health_metrics],
            "recommendations": self._generate_recommendations(health_metrics),
        }

    async def detect_stagnation(self, user_id: str, history: list[float]) -> dict:
        if len(history) < 10:
            return {"stagnant": False, "reason": "Insufficient data"}

        recent = history[-5:]
        older = history[-10:-5]
        recent_avg = sum(recent) / len(recent)
        older_avg = sum(older) / len(older)
        change = abs(recent_avg - older_avg)

        return {
            "stagnant": change < 2,
            "recent_avg": round(recent_avg, 1),
            "older_avg": round(older_avg, 1),
            "change": round(change, 1),
            "recommendation": "Try new challenge types" if change < 2 else "Keep up the good work",
        }

    def _generate_recommendations(self, metrics: list[HealthMetric]) -> list[str]:
        recs = []
        for m in metrics:
            if m.status == "critical":
                if m.name == "cognitive_growth":
                    recs.append("Consider changing difficulty level")
                elif m.name == "engagement":
                    recs.append("Take a break or try different challenge types")
                elif m.name == "improvement_velocity":
                    recs.append("Review foundational concepts")
            elif m.status == "warning":
                if m.name == "consistency":
                    recs.append("Try to practice more regularly")
        return recs

    def get_health_history(self, user_id: str) -> list[dict]:
        return [{"name": m.name, "value": m.value, "status": m.status} for m in self._health_data.get(user_id, [])[-20:]]
