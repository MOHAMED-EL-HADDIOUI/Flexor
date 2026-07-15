"""Future Scenario Engine — Analyze possible futures, strategic decisions, risks."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class FutureScenario:
    id: str
    name: str
    probability: float
    impact: str
    key_factors: list[str]
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class FutureScenarioEngine:
    def __init__(self):
        self._scenarios: list[FutureScenario] = []
        self._counter = 0

    async def analyze_future(self, current_state: dict, factors: list[dict]) -> list[dict]:
        scenarios = []
        for factor in factors:
            self._counter += 1
            scenario = FutureScenario(
                id=f"future_{self._counter}",
                name=f"Future: {factor.get('name', 'unknown')}",
                probability=factor.get("probability", 0.5),
                impact=factor.get("impact", "medium"),
                key_factors=[factor.get("name", "")],
            )
            self._scenarios.append(scenario)
            scenarios.append({"id": scenario.id, "name": scenario.name, "probability": scenario.probability, "impact": scenario.impact})

        return scenarios

    async def evaluate_decision(self, decision: dict, scenarios: list[dict]) -> dict:
        positive_scenarios = [s for s in scenarios if s.get("impact") == "positive"]
        negative_scenarios = [s for s in scenarios if s.get("impact") == "negative"]

        positive_prob = sum(s.get("probability", 0) for s in positive_scenarios)
        negative_prob = sum(s.get("probability", 0) for s in negative_scenarios)

        return {
            "decision": decision.get("description"),
            "positive_probability": round(positive_prob, 2),
            "negative_probability": round(negative_prob, 2),
            "recommendation": "Proceed" if positive_prob > negative_prob else "Reconsider",
            "risk_level": "low" if negative_prob < 0.2 else "medium" if negative_prob < 0.5 else "high",
        }

    async def predict_trends(self, historical_data: list[dict]) -> list[dict]:
        trends = []
        if len(historical_data) >= 5:
            recent = historical_data[-5:]
            older = historical_data[-10:-5] if len(historical_data) >= 10 else historical_data[:5]

            for key in recent[0].keys() if recent else []:
                recent_vals = [d.get(key, 0) for d in recent if isinstance(d.get(key), (int, float))]
                older_vals = [d.get(key, 0) for d in older if isinstance(d.get(key), (int, float))]

                if recent_vals and older_vals:
                    recent_avg = sum(recent_vals) / len(recent_vals)
                    older_avg = sum(older_vals) / len(older_vals)
                    trend = "growing" if recent_avg > older_avg * 1.1 else "declining" if recent_avg < older_avg * 0.9 else "stable"
                    trends.append({"metric": key, "trend": trend, "change": round(recent_avg - older_avg, 2)})

        return trends

    def get_scenarios(self) -> list[dict]:
        return [{"id": s.id, "name": s.name, "probability": s.probability, "impact": s.impact} for s in self._scenarios[-20:]]
