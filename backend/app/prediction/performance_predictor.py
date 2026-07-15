"""Performance Predictor — Predict future performance and learning speed."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import math


@dataclass
class Prediction:
    metric: str
    predicted_value: float
    confidence: float
    factors: dict[str, Any] = field(default_factory=dict)


class PerformancePredictor:
    def __init__(self):
        self._predictions: list[Prediction] = []

    async def predict_performance(self, user_id: str, history: list[float], context: dict) -> dict:
        if len(history) < 3:
            return {"predicted_score": 50, "confidence": 0.3, "factors": {"data_points": len(history)}}

        recent = history[-5:]
        older = history[-10:-5] if len(history) >= 10 else history[:5]

        recent_avg = sum(recent) / len(recent)
        older_avg = sum(older) / len(older) if older else recent_avg
        trend = recent_avg - older_avg

        predicted = recent_avg + trend * 0.3
        predicted = predicted * 0.9 + 50 * 0.1
        predicted = max(0, min(100, predicted))

        variance = sum((s - sum(history)/len(history))**2 for s in history) / len(history)
        confidence = max(0.3, min(0.9, 1 - variance / 1000))

        prediction = Prediction(metric="performance", predicted_value=round(predicted, 1), confidence=round(confidence, 2), factors={"trend": round(trend, 2), "recent_avg": round(recent_avg, 1)})
        self._predictions.append(prediction)

        return {
            "predicted_score": round(predicted, 1),
            "confidence": round(confidence, 2),
            "trend": "improving" if trend > 2 else "declining" if trend < -2 else "stable",
            "factors": {"trend": round(trend, 2), "recent_average": round(recent_avg, 1), "older_average": round(older_avg, 1)},
        }

    async def predict_learning_speed(self, user_id: str, history: list[dict]) -> dict:
        if len(history) < 5:
            return {"speed": 1.0, "confidence": 0.3}

        improvements = []
        for i in range(1, len(history)):
            prev = history[i-1].get("score", 50)
            curr = history[i].get("score", 50)
            improvements.append(curr - prev)

        avg_improvement = sum(improvements) / len(improvements) if improvements else 0
        speed = max(0.1, min(3.0, 1.0 + avg_improvement * 0.1))

        return {"speed": round(speed, 2), "confidence": round(min(0.9, len(history) * 0.05), 2), "avg_improvement": round(avg_improvement, 2)}

    async def predict_dropout_risk(self, user_id: str, context: dict) -> dict:
        days_since = context.get("days_since_last_activity", 0)
        streak = context.get("streak_days", 0)
        avg_score = context.get("avg_score", 50)

        risk = 0.2
        if days_since > 7:
            risk += 0.3
        elif days_since > 3:
            risk += 0.15
        if streak < 3:
            risk += 0.1
        if avg_score < 40:
            risk += 0.15

        risk = min(0.95, risk)
        return {"risk": round(risk, 2), "level": "high" if risk > 0.7 else "medium" if risk > 0.4 else "low", "factors": {"days_since": days_since, "streak": streak, "avg_score": avg_score}}

    def get_predictions(self) -> list[dict]:
        return [{"metric": p.metric, "value": p.predicted_value, "confidence": p.confidence} for p in self._predictions[-20:]]
