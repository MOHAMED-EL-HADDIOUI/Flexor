"""Global Resource Manager — Manage compute, energy, knowledge, infrastructure."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Resource:
    id: str
    resource_type: str
    capacity: float
    utilization: float = 0.0
    status: str = "available"


class GlobalResourceManager:
    def __init__(self):
        self._resources: dict[str, Resource] = {}
        self._allocations: list[dict] = []
        self._counter = 0

    def register_resource(self, resource_type: str, capacity: float) -> Resource:
        self._counter += 1
        resource = Resource(id=f"res_{self._counter}", resource_type=resource_type, capacity=capacity)
        self._resources[resource.id] = resource
        return resource

    async def allocate_resource(self, resource_id: str, amount: float) -> dict:
        resource = self._resources.get(resource_id)
        if not resource:
            return {"error": "Resource not found"}

        if resource.utilization + amount > resource.capacity:
            return {"error": "Insufficient capacity"}

        resource.utilization += amount
        self._allocations.append({
            "resource_id": resource_id,
            "amount": amount,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"resource_id": resource_id, "allocated": amount, "utilization": round(resource.utilization / resource.capacity * 100, 1)}

    async def optimize_allocation(self) -> dict:
        optimizations = []
        for resource in self._resources.values():
            utilization = resource.utilization / max(resource.capacity, 1)
            if utilization < 0.3:
                optimizations.append({"resource": resource.id, "type": resource.resource_type, "recommendation": "Scale down", "current_utilization": round(utilization * 100, 1)})
            elif utilization > 0.8:
                optimizations.append({"resource": resource.id, "type": resource.resource_type, "recommendation": "Scale up", "current_utilization": round(utilization * 100, 1)})

        return {"optimizations": optimizations, "total_resources": len(self._resources)}

    def get_resources(self) -> list[dict]:
        return [{"id": r.id, "type": r.resource_type, "capacity": r.capacity, "utilization": round(r.utilization / max(r.capacity, 1) * 100, 1), "status": r.status} for r in self._resources.values()]

    def get_stats(self) -> dict:
        return {"total_resources": len(self._resources), "total_allocations": len(self._allocations)}
