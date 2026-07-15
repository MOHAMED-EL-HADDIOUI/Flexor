"""Meta Evolution Engine — Observe → Understand → Invent → Experiment → Deploy."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class EvolutionCycle:
    id: str
    phase: str
    description: str
    result: dict = field(default_factory=dict)
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class MetaEvolutionEngine:
    def __init__(self):
        self._cycles: list[EvolutionCycle] = []
        self._inventions: list[dict] = []
        self._counter = 0

    async def start_cycle(self, description: str) -> dict:
        self._counter += 1
        cycle = EvolutionCycle(id=f"cycle_{self._counter}", phase="observe", description=description)
        self._cycles.append(cycle)
        return {"cycle_id": cycle.id, "phase": "observe"}

    async def advance_cycle(self, cycle_id: str, result: dict) -> dict:
        cycle = next((c for c in self._cycles if c.id == cycle_id), None)
        if not cycle:
            return {"error": "Cycle not found"}

        phases = ["observe", "understand", "invent", "experiment", "deploy"]
        current_idx = phases.index(cycle.phase) if cycle.phase in phases else 0
        if current_idx < len(phases) - 1:
            cycle.phase = phases[current_idx + 1]
        else:
            cycle.status = "completed"
            self._inventions.append({
                "cycle_id": cycle_id,
                "description": cycle.description,
                "result": result,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })

        return {"cycle_id": cycle_id, "phase": cycle.phase, "status": cycle.status}

    async def observe(self, metrics: dict) -> dict:
        return {"observations": list(metrics.items()), "status": "observed"}

    async def understand(self, observations: list[dict]) -> dict:
        return {"insights": len(observations), "status": "understood"}

    async def invent(self, insights: list[dict]) -> dict:
        inventions = []
        for insight in insights:
            inventions.append({"idea": f"New capability based on {insight[0]}", "potential": "high"})
        self._inventions.extend(inventions)
        return {"inventions": len(inventions), "status": "invented"}

    async def experiment(self, invention: dict) -> dict:
        return {"invention": invention.get("idea", "unknown"), "experiment_designed": True, "duration": "14 days"}

    async def deploy(self, validated_change: dict) -> dict:
        return {"status": "deployed", "change": validated_change.get("idea", "unknown")}

    def get_cycles(self) -> list[dict]:
        return [{"id": c.id, "phase": c.phase, "description": c.description, "status": c.status} for c in self._cycles[-20:]]

    def get_inventions(self) -> list[dict]:
        return self._inventions[-20:]
