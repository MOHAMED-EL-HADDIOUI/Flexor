"""Decision Simulation Engine — Simulate business decisions and scenarios."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Simulation:
    id: str
    name: str
    scenario: dict
    outcome: dict
    confidence: float


class DecisionSimulationEngine:
    def __init__(self):
        self._simulations: list[Simulation] = []
        self._counter = 0

    async def simulate_decision(self, decision: dict, context: dict) -> dict:
        self._counter += 1
        risk = decision.get("risk_level", "medium")
        potential_return = decision.get("potential_return", 10)

        simulated_outcome = {
            "risk": risk,
            "expected_return": round(potential_return * 0.8, 1),
            "probability_of_success": 0.7 if risk == "low" else 0.5 if risk == "medium" else 0.3,
            "time_to_impact": decision.get("timeline", "3 months"),
        }

        simulation = Simulation(
            id=f"sim_{self._counter}",
            name=decision.get("name", "decision"),
            scenario=decision,
            outcome=simulated_outcome,
            confidence=0.7,
        )
        self._simulations.append(simulation)

        return {
            "decision": decision.get("name"),
            "simulated_outcome": simulated_outcome,
            "recommendation": "Proceed" if simulated_outcome["probability_of_success"] > 0.5 else "Reconsider",
        }

    async def compare_scenarios(self, scenarios: list[dict]) -> dict:
        results = []
        for scenario in scenarios:
            result = await self.simulate_decision(scenario, {})
            results.append({"scenario": scenario.get("name"), "outcome": result["simulated_outcome"]})

        best = max(results, key=lambda r: r["outcome"]["expected_return"])
        return {"scenarios": results, "recommended": best["scenario"]}

    def get_simulations(self) -> list[dict]:
        return [{"id": s.id, "name": s.name, "outcome": s.outcome} for s in self._simulations[-20:]]
