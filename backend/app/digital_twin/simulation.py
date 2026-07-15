"""Twin Simulation Engine — Simulate learning strategies and predict outcomes."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class SimulationScenario:
    id: str
    name: str
    strategy: dict[str, Any]
    predicted_outcome: dict[str, Any]
    confidence: float


class TwinSimulationEngine:
    def __init__(self):
        self._scenarios: list[SimulationScenario] = []

    async def simulate_strategy(self, user_id: str, current_state: dict, strategy: dict) -> dict:
        current_score = current_state.get("overall_score", 50)
        difficulty = strategy.get("difficulty", "medium")
        frequency = strategy.get("frequency", "daily")
        coaching = strategy.get("coaching_style", "socratic")

        difficulty_multiplier = {"easy": 0.7, "medium": 1.0, "hard": 1.3, "expert": 1.6}
        frequency_multiplier = {"daily": 1.2, "frequent": 1.1, "weekly": 0.9, "occasional": 0.7}
        coaching_multiplier = {"socratic": 1.1, "direct": 1.0, "gentle": 0.9}

        predicted_improvement = (
            difficulty_multiplier.get(difficulty, 1.0) *
            frequency_multiplier.get(frequency, 1.0) *
            coaching_multiplier.get(coaching, 1.0) *
            5
        )

        predicted_score = min(100, current_score + predicted_improvement)

        scenario = SimulationScenario(
            id=f"sim_{len(self._scenarios) + 1}",
            name=f"Strategy for {user_id}",
            strategy=strategy,
            predicted_outcome={"score": round(predicted_score, 1), "improvement": round(predicted_improvement, 1)},
            confidence=0.7,
        )
        self._scenarios.append(scenario)

        return {
            "current_score": current_score,
            "predicted_score": round(predicted_score, 1),
            "improvement": round(predicted_improvement, 1),
            "factors": {
                "difficulty_impact": difficulty_multiplier.get(difficulty, 1.0),
                "frequency_impact": frequency_multiplier.get(frequency, 1.0),
                "coaching_impact": coaching_multiplier.get(coaching, 1.0),
            },
        }

    async def compare_strategies(self, user_id: str, current_state: dict, strategies: list[dict]) -> dict:
        results = []
        for strategy in strategies:
            result = await self.simulate_strategy(user_id, current_state, strategy)
            results.append({"strategy": strategy, "predicted_score": result["predicted_score"], "improvement": result["improvement"]})

        best = max(results, key=lambda r: r["predicted_score"])
        return {"strategies": results, "recommended": best["strategy"], "best_score": best["predicted_score"]}

    async def predict_intervention(self, user_id: str, current_state: dict, intervention: dict) -> dict:
        intervention_type = intervention.get("type", "challenge_adjustment")
        impact = intervention.get("impact", 5)

        return {
            "intervention": intervention_type,
            "current_state": current_state,
            "predicted_impact": impact,
            "predicted_score": min(100, current_state.get("overall_score", 50) + impact),
            "confidence": 0.75,
        }

    def get_scenarios(self) -> list[dict]:
        return [{"id": s.id, "name": s.name, "outcome": s.predicted_outcome, "confidence": s.confidence} for s in self._scenarios[-20:]]
