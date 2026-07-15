"""Intelligence Analytics — Provide trends, predictions, optimization insights."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AnalyticsInsight:
    id: str
    insight_type: str
    description: str
    confidence: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceAnalytics:
    def __init__(self):
        self._insights: list[AnalyticsInsight] = []
        self._metrics: dict[str, list[float]] = {}
        self._counter = 0

    def record_metric(self, name: str, value: float):
        if name not in self._metrics:
            self._metrics[name] = []
        self._metrics[name].append(value)
        if len(self._metrics[name]) > 1000:
            self._metrics[name] = self._metrics[name][-1000:]

    async def analyze_trends(self) -> list[dict]:
        trends = []
        for name, values in self._metrics.items():
            if len(values) >= 10:
                recent = values[-10:]
                older = values[-20:-10] if len(values) >= 20 else values[:10]
                recent_avg = sum(recent) / len(recent)
                older_avg = sum(older) / len(older)
                change = recent_avg - older_avg
                trend = "improving" if change > 2 else "declining" if change < -2 else "stable"
                trends.append({"metric": name, "trend": trend, "change": round(change, 2)})
        return trends

    async def generate_insights(self) -> list[dict]:
        insights = []
        for name, values in self._metrics.items():
            if len(values) >= 5:
                avg = sum(values[-5:]) / 5
                if avg > 80:
                    insights.append({"metric": name, "insight": f"Performing excellently ({avg:.1f})", "confidence": 0.8})
                elif avg < 40:
                    insights.append({"metric": name, "insight": f"Needs improvement ({avg:.1f})", "confidence": 0.8})
        return insights

    async def predict未来(self, metric_name: str, days: int = 7) -> dict:
        values = self._metrics.get(metric_name, [])
        if len(values) < 5:
            return {"metric": metric_name, "prediction": "insufficient_data"}

        recent = values[-5:]
        avg = sum(recent) / len(recent)
        trend = (recent[-1] - recent[0]) / len(recent)

        predicted = avg + trend * days
        return {
            "metric": metric_name,
            "current_avg": round(avg, 2),
            "predicted": round(predicted, 2),
            "days": days,
            "confidence": round(min(0.9, len(values) * 0.05), 2),
        }

    def get_insights(self) -> list[dict]:
        return [{"id": i.id, "type": i.insight_type, "description": i.description, "confidence": i.confidence} for i in self._insights[-20:]]
