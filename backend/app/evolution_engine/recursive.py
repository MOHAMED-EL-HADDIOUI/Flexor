"""Recursive Improvement Engine — Analyze → Design → Experiment → Validate → Upgrade."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ImprovementCycle:
    id: str
    phase: str
    description: str
    result: dict = field(default_factory=dict)
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class RecursiveImprovementEngine:
    def __init__(self):
        self._cycles: list[ImprovementCycle] = []
        self._improvements: list[dict] = []
        self._counter = 0

    async def start_cycle(self, description: str) -> dict:
        self._counter += 1
        cycle = ImprovementCycle(id=f"cycle_{self._counter}", phase="analyze", description=description)
        self._cycles.append(cycle)
        return {"cycle_id": cycle.id, "phase": "analyze"}

    async def advance_cycle(self, cycle_id: str, result: dict) -> dict:
        cycle = next((c for c in self._cycles if c.id == cycle_id), None)
        if not cycle:
            return {"error": "Cycle not found"}

        phases = ["analyze", "design", "experiment", "validate", "upgrade"]
        current_idx = phases.index(cycle.phase) if cycle.phase in phases else 0
        if current_idx < len(phases) - 1:
            cycle.phase = phases[current_idx + 1]
        else:
            cycle.status = "completed"
            self._improvements.append({
                "cycle_id": cycle_id,
                "description": cycle.description,
                "result": result,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })

        return {"cycle_id": cycle_id, "phase": cycle.phase, "status": cycle.status}

    async def analyze(self, metrics: dict) -> dict:
        issues = []
        for metric, value in metrics.items():
            if isinstance(value, (int, float)):
                if metric == "error_rate" and value > 0.05:
                    issues.append({"metric": metric, "value": value, "issue": "High error rate"})
                elif metric == "latency" and value > 1000:
                    issues.append({"metric": metric, "value": value, "issue": "High latency"})
        return {"issues": issues, "analysis_complete": True}

    async def design(self, issues: list[dict]) -> dict:
        solutions = []
        for issue in issues:
            solutions.append({"issue": issue.get("issue"), "solution": f"Optimize {issue.get('metric', 'unknown')}", "priority": "high"})
        return {"solutions": solutions, "design_complete": True}

    async def experiment(self, solution: dict) -> dict:
        return {"solution": solution.get("solution"), "experiment_designed": True, "duration": "7 days"}

    async def validate(self, experiment_results: dict) -> dict:
        significant = experiment_results.get("improvement", 0) > 5
        return {"significant": significant, "recommendation": "Deploy" if significant else "Iterate"}

    async def upgrade(self, validated_change: dict) -> dict:
        return {"status": "upgraded", "change": validated_change.get("solution", "unknown")}

    def get_cycles(self) -> list[dict]:
        return [{"id": c.id, "phase": c.phase, "description": c.description, "status": c.status} for c in self._cycles[-20:]]

    def get_improvements(self) -> list[dict]:
        return self._improvements[-20:]
