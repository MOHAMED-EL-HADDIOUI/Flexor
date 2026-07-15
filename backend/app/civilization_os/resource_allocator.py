"""Resource Allocation Engine — Optimize compute, knowledge, agents, human expertise, economic resources."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ResourceAllocation:
    resource_type: str
    current: float
    optimized: float
    savings: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ResourceAllocationEngine:
    def __init__(self):
        self._allocations: list[ResourceAllocation] = []
        self._budgets: dict[str, float] = {}

    async def optimize_compute(self, current_usage: dict) -> dict:
        total = current_usage.get("total", 100)
        used = current_usage.get("used", 50)
        utilization = used / max(total, 1)

        optimized = int(used * 1.2)
        savings = max(0, total - optimized) * 0.1

        allocation = ResourceAllocation(resource_type="compute", current=total, optimized=optimized, savings=savings)
        self._allocations.append(allocation)

        return {"current": total, "optimized": optimized, "utilization": round(utilization * 100, 1), "savings": round(savings, 2)}

    async def optimize_knowledge(self, knowledge_data: dict) -> dict:
        total_items = knowledge_data.get("total_items", 0)
        active_items = knowledge_data.get("active_items", 0)
        utilization = active_items / max(total_items, 1)

        return {"total_items": total_items, "active_items": active_items, "utilization": round(utilization * 100, 1), "recommendation": "Archive inactive items" if utilization < 0.5 else "Maintain current knowledge base"}

    async def optimize_agents(self, agent_data: dict) -> dict:
        total_agents = agent_data.get("total_agents", 0)
        active_agents = agent_data.get("active_agents", 0)
        utilization = active_agents / max(total_agents, 1)

        return {"total_agents": total_agents, "active_agents": active_agents, "utilization": round(utilization * 100, 1), "recommendation": "Scale down idle agents" if utilization < 0.3 else "Maintain current fleet"}

    async def optimize_economic(self, economic_data: dict) -> dict:
        total_budget = economic_data.get("total_budget", 10000)
        spent = economic_data.get("spent", 5000)
        remaining = total_budget - spent

        return {"total_budget": total_budget, "spent": spent, "remaining": remaining, "utilization": round(spent / max(total_budget, 1) * 100, 1), "recommendation": f"Remaining budget: ${remaining:,.0f}"}

    def set_budget(self, resource_type: str, budget: float):
        self._budgets[resource_type] = budget

    def get_budgets(self) -> dict:
        return self._budgets

    def get_allocations(self) -> list[dict]:
        return [{"type": a.resource_type, "current": a.current, "optimized": a.optimized, "savings": a.savings} for a in self._allocations[-20:]]
