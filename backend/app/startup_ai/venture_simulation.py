"""Venture Simulation Engine — Simulate market scenarios, competition, financial outcomes."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class VentureSimulation:
    id: str
    name: str
    scenario: dict
    outcome: dict
    confidence: float


class VentureSimulationEngine:
    def __init__(self):
        self._simulations: list[VentureSimulation] = []
        self._counter = 0

    async def simulate_market(self, scenario: dict) -> dict:
        self._counter += 1
        market_size = scenario.get("market_size", 1000000)
        growth_rate = scenario.get("growth_rate", 0.1)
        competition = scenario.get("competition_level", "medium")

        projected_revenue = market_size * growth_rate * 0.01
        competition_factor = {"low": 0.8, "medium": 0.6, "high": 0.4}.get(competition, 0.6)

        simulation = VentureSimulation(
            id=f"sim_{self._counter}",
            name=f"Market Simulation {self._counter}",
            scenario=scenario,
            outcome={
                "projected_revenue": round(projected_revenue * competition_factor, 2),
                "market_share": round(competition_factor * 10, 1),
                "break_even_months": max(6, int(100000 / max(projected_revenue * competition_factor, 1))),
            },
            confidence=0.7,
        )
        self._simulations.append(simulation)

        return {"simulation_id": simulation.id, "outcome": simulation.outcome}

    async def simulate_competition(self, competitors: list[dict]) -> dict:
        total_market = sum(c.get("market_share", 0) for c in competitors)
        return {
            "total_competitors": len(competitors),
            "total_market_share": round(total_market, 1),
            "opportunity_score": round(max(0, 100 - total_market), 1),
        }

    def get_simulations(self) -> list[dict]:
        return [{"id": s.id, "name": s.name, "outcome": s.outcome, "confidence": s.confidence} for s in self._simulations[-20:]]
