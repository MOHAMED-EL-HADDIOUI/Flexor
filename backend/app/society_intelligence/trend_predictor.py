"""Trend Prediction Engine — Predict emerging skills, technology trends, market evolution."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Trend:
    name: str
    category: str
    momentum: float
    confidence: float
    predicted_peak: str


class TrendPredictionEngine:
    def __init__(self):
        self._trends: list[Trend] = []
        self._predictions: list[dict] = []

    async def analyze_trends(self, data: list[dict]) -> list[dict]:
        trend_counts = {}
        for item in data:
            category = item.get("category", "unknown")
            trend_counts[category] = trend_counts.get(category, 0) + 1

        trends = []
        for category, count in trend_counts.items():
            if count > 5:
                trend = Trend(
                    name=f"{category}_growth",
                    category=category,
                    momentum=count / max(len(data), 1),
                    confidence=min(0.9, count / 50),
                    predicted_peak="6 months",
                )
                self._trends.append(trend)
                trends.append({"name": trend.name, "momentum": round(trend.momentum, 2), "confidence": round(trend.confidence, 2)})

        return trends

    async def predict_emerging_skills(self, historical_data: list[dict]) -> list[dict]:
        skill_growth = {}
        for item in historical_data:
            for skill in item.get("skills", []):
                skill_growth[skill] = skill_growth.get(skill, 0) + 1

        emerging = sorted(skill_growth.items(), key=lambda x: x[1], reverse=True)[:5]
        return [{"skill": s, "growth_score": g} for s, g in emerging]

    async def predict_market_evolution(self, current_state: dict) -> dict:
        return {
            "current_state": current_state,
            "predicted_changes": [
                {"area": "AI_adoption", "direction": "increasing", "confidence": 0.8},
                {"area": "skill_diversity", "direction": "increasing", "confidence": 0.7},
                {"area": "automation", "direction": "increasing", "confidence": 0.85},
            ],
        }

    def get_trends(self) -> list[dict]:
        return [{"name": t.name, "category": t.category, "momentum": round(t.momentum, 2)} for t in self._trends[-20:]]
