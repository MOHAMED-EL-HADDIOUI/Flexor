"""Resource Prediction Engine — Predict demand, shortages, optimization opportunities."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ResourcePrediction:
    resource_type: str
    current_demand: float
    predicted_demand: float
    shortage_risk: str
    optimization_opportunity: str


class ResourcePredictionEngine:
    def __init__(self):
        self._predictions: list[ResourcePrediction] = []

    async def predict_demand(self, resource_type: str, historical_data: list[float]) -> dict:
        if len(historical_data) < 3:
            return {"resource": resource_type, "prediction": "insufficient_data"}

        recent = historical_data[-3:]
        avg = sum(recent) / len(recent)
        trend = (recent[-1] - recent[0]) / max(len(recent) - 1, 1)

        predicted = avg + trend * 7
        shortage_risk = "high" if predicted > avg * 1.5 else "medium" if predicted > avg * 1.2 else "low"

        return {
            "resource": resource_type,
            "current_avg": round(avg, 2),
            "predicted_7_days": round(predicted, 2),
            "shortage_risk": shortage_risk,
            "recommendation": "Scale up" if shortage_risk == "high" else "Monitor",
        }

    async def identify_shortages(self, resources: list[dict]) -> list[dict]:
        shortages = []
        for resource in resources:
            utilization = resource.get("utilization", 0)
            if utilization > 0.8:
                shortages.append({
                    "resource": resource.get("type", "unknown"),
                    "utilization": round(utilization * 100, 1),
                    "risk": "high" if utilization > 0.9 else "medium",
                    "recommendation": "Increase capacity",
                })
        return shortages

    async def find_optimization_opportunities(self, resources: list[dict]) -> list[dict]:
        opportunities = []
        for resource in resources:
            utilization = resource.get("utilization", 0)
            if utilization < 0.3:
                opportunities.append({
                    "resource": resource.get("type", "unknown"),
                    "utilization": round(utilization * 100, 1),
                    "opportunity": "Reduce allocated resources",
                    "potential_savings": round((1 - utilization) * resource.get("capacity", 0) * 0.1, 2),
                })
        return opportunities

    def get_predictions(self) -> list[dict]:
        return [{"resource": p.resource_type, "predicted": p.predicted_demand, "risk": p.shortage_risk} for p in self._predictions[-20:]]
