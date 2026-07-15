"""Civilization Simulator — Simulate organizations, economies, knowledge networks, AI societies."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class SimulationScenario:
    id: str
    name: str
    parameters: dict
    outcome: dict
    confidence: float
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CivilizationSimulator:
    def __init__(self):
        self._scenarios: list[SimulationScenario] = []
        self._counter = 0

    async def simulate_organization(self, org_data: dict) -> dict:
        self._counter += 1
        size = org_data.get("size", 10)
        ai_agents = org_data.get("ai_agents", 5)

        productivity = size * 1.2 + ai_agents * 2.5
        efficiency = ai_agents / max(size, 1) * 100

        scenario = SimulationScenario(
            id=f"sim_{self._counter}",
            name=f"Org Simulation {self._counter}",
            parameters=org_data,
            outcome={"productivity": round(productivity, 1), "efficiency": round(efficiency, 1), "recommended_ai_ratio": round(min(0.8, ai_agents / max(size, 1) + 0.1), 2)},
            confidence=0.75,
        )
        self._scenarios.append(scenario)

        return {"simulation_id": scenario.id, "outcome": scenario.outcome}

    async def simulate_economy(self, economy_data: dict) -> dict:
        market_size = economy_data.get("market_size", 1000000)
        ai_adoption = economy_data.get("ai_adoption", 0.3)

        projected_growth = market_size * (1 + ai_adoption * 0.2)
        ai_contribution = projected_growth * ai_adoption * 0.1

        return {
            "current_market": market_size,
            "projected_growth": round(projected_growth, 0),
            "ai_contribution": round(ai_contribution, 0),
            "ai_adoption_impact": f"{ai_adoption * 100:.0f}% adoption drives {ai_adoption * 20:.0f}% growth",
        }

    async def simulate_knowledge_network(self, network_data: dict) -> dict:
        nodes = network_data.get("nodes", 100)
        connections = network_data.get("connections", 500)
        density = connections / max(nodes * (nodes - 1) / 2, 1)

        return {
            "nodes": nodes,
            "connections": connections,
            "density": round(density, 4),
            "knowledge_flow": round(density * nodes * 10, 0),
            "recommendation": "Increase connectivity" if density < 0.1 else "Optimize knowledge routing",
        }

    async def simulate_ai_society(self, society_data: dict) -> dict:
        agents = society_data.get("agents", 50)
        collaboration_rate = society_data.get("collaboration_rate", 0.5)

        productivity = agents * collaboration_rate * 2.5
        innovation = agents * (1 - collaboration_rate) * 1.5

        return {
            "agents": agents,
            "productivity": round(productivity, 1),
            "innovation": round(innovation, 1),
            "optimal_collaboration_rate": round(min(0.7, collaboration_rate + 0.1), 2),
        }

    def get_scenarios(self) -> list[dict]:
        return [{"id": s.id, "name": s.name, "outcome": s.outcome, "confidence": s.confidence} for s in self._scenarios[-20:]]
