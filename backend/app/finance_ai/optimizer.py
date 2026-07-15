"""Resource Optimization Engine — Optimize compute, human resources, capital allocation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class OptimizationPlan:
    id: str
    resource_type: str
    current_allocation: dict
    optimized_allocation: dict
    expected_savings: float
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ResourceOptimizationEngine:
    def __init__(self):
        self._plans: list[OptimizationPlan] = []
        self._counter = 0

    async def optimize_compute(self, current_usage: dict) -> dict:
        self._counter += 1
        total_cpu = current_usage.get("total_cpu", 100)
        used_cpu = current_usage.get("used_cpu", 50)
        utilization = used_cpu / max(total_cpu, 1)

        optimized = {
            "recommended_cpu": int(used_cpu * 1.2),
            "current_utilization": round(utilization * 100, 1),
            "potential_savings": round((total_cpu - used_cpu * 1.2) * 0.1, 2),
        }

        plan = OptimizationPlan(
            id=f"opt_{self._counter}",
            resource_type="compute",
            current_allocation=current_usage,
            optimized_allocation=optimized,
            expected_savings=optimized["potential_savings"],
        )
        self._plans.append(plan)

        return optimized

    async def optimize_human_resources(self, hr_data: dict) -> dict:
        team_size = hr_data.get("team_size", 10)
        productivity = hr_data.get("avg_productivity", 0.7)

        recommended_size = max(1, int(team_size * productivity))
        return {
            "current_team_size": team_size,
            "recommended_size": recommended_size,
            "productivity_score": round(productivity * 100, 1),
            "optimization": "Focus on quality over quantity" if productivity < 0.7 else "Maintain current team",
        }

    async def optimize_capital(self, capital_data: dict) -> dict:
        total_capital = capital_data.get("total_capital", 1000000)
        allocations = capital_data.get("allocations", {})

        optimized = {}
        for area, current in allocations.items():
            optimized[area] = round(current * 1.1, 2)

        return {"current_total": total_capital, "optimized_allocations": optimized, "expected_roi_improvement": "10%"}

    def get_plans(self) -> list[dict]:
        return [{"id": p.id, "type": p.resource_type, "savings": p.expected_savings} for p in self._plans[-20:]]
