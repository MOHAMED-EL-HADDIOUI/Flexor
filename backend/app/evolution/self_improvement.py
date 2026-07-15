"""Self Improvement Loop — Observe → Analyze → Experiment → Validate → Deploy."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ImprovementCycle:
    id: str
    phase: str  # observe, analyze, experiment, validate, deploy
    description: str
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class SelfImprovementLoop:
    def __init__(self):
        self._cycles: list[ImprovementCycle] = []
        self._counter = 0
        self._current_phase = "observe"

    async def start_cycle(self, description: str) -> dict:
        self._counter += 1
        cycle = ImprovementCycle(
            id=f"cycle_{self._counter}",
            phase="observe",
            description=description,
        )
        self._cycles.append(cycle)
        return {"cycle_id": cycle.id, "phase": "observe", "description": description}

    async def advance_phase(self, cycle_id: str, result: dict) -> dict:
        cycle = next((c for c in self._cycles if c.id == cycle_id), None)
        if not cycle:
            return {"error": "Cycle not found"}

        phases = ["observe", "analyze", "experiment", "validate", "deploy"]
        current_idx = phases.index(cycle.phase)
        if current_idx < len(phases) - 1:
            cycle.phase = phases[current_idx + 1]
        else:
            cycle.status = "completed"

        return {"cycle_id": cycle_id, "phase": cycle.phase, "status": cycle.status}

    async def observe(self, metrics: dict) -> dict:
        observations = []
        for metric, value in metrics.items():
            if isinstance(value, (int, float)):
                observations.append({"metric": metric, "value": value, "status": "normal"})
        return {"observations": observations}

    async def analyze(self, observations: list[dict]) -> dict:
        issues = [o for o in observations if o.get("status") == "issue"]
        return {"issues": len(issues), "analysis": f"Found {len(issues)} issues to address"}

    async def experiment(self, hypothesis: str) -> dict:
        return {"hypothesis": hypothesis, "status": "designed", "expected_duration": "7 days"}

    async def validate(self, experiment_results: dict) -> dict:
        significant = experiment_results.get("p_value", 1) < 0.05
        return {"significant": significant, "recommendation": "Deploy" if significant else "Iterate"}

    async def deploy(self, validated_change: dict) -> dict:
        return {"status": "deployed", "change": validated_change.get("name", "unknown")}

    def get_cycles(self) -> list[dict]:
        return [{"id": c.id, "phase": c.phase, "description": c.description, "status": c.status} for c in self._cycles[-20:]]
