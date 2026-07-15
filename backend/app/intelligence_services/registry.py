"""Intelligence Service Registry — Register AI capabilities, agents, workflows, models."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class IntelligenceService:
    id: str
    name: str
    service_type: str  # capability, agent, workflow, model
    description: str
    quality_score: float = 0.0
    cost_per_use: float = 0.0
    usage_count: int = 0
    status: str = "active"
    registered_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceServiceRegistry:
    def __init__(self):
        self._services: dict[str, IntelligenceService] = {}
        self._counter = 0

    def register_service(self, name: str, service_type: str, description: str, cost_per_use: float = 0.0) -> IntelligenceService:
        self._counter += 1
        service = IntelligenceService(id=f"svc_{self._counter}", name=name, service_type=service_type, description=description, cost_per_use=cost_per_use)
        self._services[service.id] = service
        return service

    def search_services(self, query: str | None = None, service_type: str | None = None) -> list[dict]:
        services = list(self._services.values())
        if query:
            query_lower = query.lower()
            services = [s for s in services if query_lower in s.name.lower() or query_lower in s.description.lower()]
        if service_type:
            services = [s for s in services if s.service_type == service_type]
        return [{"id": s.id, "name": s.name, "type": s.service_type, "quality": s.quality_score, "cost": s.cost_per_use, "usage": s.usage_count} for s in services]

    def get_service(self, service_id: str) -> dict | None:
        service = self._services.get(service_id)
        if not service:
            return None
        return {"id": service.id, "name": service.name, "type": service.service_type, "quality": service.quality_score, "cost": service.cost_per_use}

    def update_quality(self, service_id: str, quality: float):
        service = self._services.get(service_id)
        if service:
            service.quality_score = service.quality_score * 0.8 + quality * 0.2

    def get_popular(self, limit: int = 10) -> list[dict]:
        sorted_services = sorted(self._services.values(), key=lambda s: s.usage_count, reverse=True)
        return [{"id": s.id, "name": s.name, "usage": s.usage_count, "quality": round(s.quality_score, 1)} for s in sorted_services[:limit]]

    def get_stats(self) -> dict:
        types = {}
        for s in self._services.values():
            types[s.service_type] = types.get(s.service_type, 0) + 1
        return {"total_services": len(self._services), "by_type": types}
