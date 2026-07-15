"""User Simulation Engine — Simulate learning paths and behavior changes."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class SimulationResult:
    user_id: str
    strategy: dict
    predicted_outcome: dict
    confidence: float


class UserSimulationEngine:
    def __init__(self):
        self._results: list[SimulationResult] = []

    async def simulate_learning_path(self, user_id: str, current_state: dict, strategy: dict) -> dict:
        current_score = current_state.get("overall_score", 50)
        difficulty = strategy.get("difficulty", "medium")
        frequency = strategy.get("frequency", "daily")

        diff_mult = {"easy": 0.7, "medium": 1.0, "hard": 1.3}.get(difficulty, 1.0)
        freq_mult = {"daily": 1.2, "weekly": 0.9, "occasional": 0.7}.get(frequency, 1.0)

        predicted_improvement = diff_mult * freq_mult * 5
        predicted_score = min(100, current_score + predicted_improvement)

        result = SimulationResult(
            user_id=user_id,
            strategy=strategy,
            predicted_outcome={"score": round(predicted_score, 1), "improvement": round(predicted_improvement, 1)},
            confidence=0.7,
        )
        self._results.append(result)

        return {
            "current_score": current_score,
            "predicted_score": round(predicted_score, 1),
            "improvement": round(predicted_improvement, 1),
            "factors": {"difficulty": diff_mult, "frequency": freq_mult},
        }

    async def simulate_intervention(self, user_id: str, current_state: dict, intervention: dict) -> dict:
        impact = intervention.get("impact", 5)
        return {
            "intervention": intervention.get("type", "unknown"),
            "current_score": current_state.get("overall_score", 50),
            "predicted_score": min(100, current_state.get("overall_score", 50) + impact),
            "impact": impact,
            "confidence": 0.75,
        }

    async def compare_strategies(self, user_id: str, current_state: dict, strategies: list[dict]) -> dict:
        results = []
        for strategy in strategies:
            result = await self.simulate_learning_path(user_id, current_state, strategy)
            results.append({"strategy": strategy, "predicted_score": result["predicted_score"]})

        best = max(results, key=lambda r: r["predicted_score"])
        return {"results": results, "recommended": best["strategy"]}

    def get_results(self) -> list[dict]:
        return [{"user_id": r.user_id, "outcome": r.predicted_outcome, "confidence": r.confidence} for r in self._results[-20:]]
