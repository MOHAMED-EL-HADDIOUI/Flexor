"""Intelligence Compute Manager — Manage AI workloads, inference resources, model routing."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ComputeResource:
    id: str
    resource_type: str
    capacity: float
    utilization: float = 0.0
    status: str = "available"


class IntelligenceComputeManager:
    def __init__(self):
        self._resources: dict[str, ComputeResource] = {}
        self._workloads: list[dict] = []
        self._counter = 0

    def register_resource(self, resource_type: str, capacity: float) -> ComputeResource:
        self._counter += 1
        resource = ComputeResource(id=f"res_{self._counter}", resource_type=resource_type, capacity=capacity)
        self._resources[resource.id] = resource
        return resource

    async def allocate_compute(self, workload: dict) -> dict:
        required = workload.get("compute_required", 10)
        for resource in self._resources.values():
            if resource.resource_type == "gpu" and resource.utilization < 0.8:
                resource.utilization += required / resource.capacity
                self._workloads.append({
                    "resource_id": resource.id,
                    "workload": workload.get("name", "unknown"),
                    "compute": required,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                })
                return {"resource_id": resource.id, "allocated": required, "utilization": round(resource.utilization * 100, 1)}

        return {"error": "No available resources"}

    async def optimize_routing(self, requests: list[dict]) -> dict:
        routed = []
        for request in requests:
            best_resource = min(self._resources.values(), key=lambda r: r.utilization)
            routed.append({"request": request.get("name", ""), "resource": best_resource.id, "utilization": round(best_resource.utilization * 100, 1)})
        return {"routed": len(routed), "avg_utilization": round(sum(r.utilization for r in self._resources.values()) / max(len(self._resources), 1) * 100, 1)}

    def get_resources(self) -> list[dict]:
        return [{"id": r.id, "type": r.resource_type, "capacity": r.capacity, "utilization": round(r.utilization * 100, 1), "status": r.status} for r in self._resources.values()]

    def get_stats(self) -> dict:
        return {"total_resources": len(self._resources), "total_workloads": len(self._workloads)}
