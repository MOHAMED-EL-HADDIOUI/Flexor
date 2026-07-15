"""Capability Registry — Register AI agents, skills, models, workflows."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Capability:
    id: str
    name: str
    capability_type: str  # agent, skill, model, workflow
    description: str
    quality_score: float = 0.0
    reliability_score: float = 0.0
    cost_per_use: float = 0.0
    usage_count: int = 0
    registered_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CapabilityRegistry:
    def __init__(self):
        self._capabilities: dict[str, Capability] = {}
        self._counter = 0

    def register(self, name: str, capability_type: str, description: str) -> Capability:
        self._counter += 1
        cap = Capability(id=f"cap_{self._counter}", name=name, capability_type=capability_type, description=description)
        self._capabilities[cap.id] = cap
        return cap

    def search(self, query: str | None = None, capability_type: str | None = None) -> list[dict]:
        caps = list(self._capabilities.values())
        if query:
            query_lower = query.lower()
            caps = [c for c in caps if query_lower in c.name.lower() or query_lower in c.description.lower()]
        if capability_type:
            caps = [c for c in caps if c.capability_type == capability_type]
        return [{"id": c.id, "name": c.name, "type": c.capability_type, "quality": c.quality_score, "usage": c.usage_count} for c in caps]

    def evaluate(self, capability_id: str, quality: float, reliability: float):
        cap = self._capabilities.get(capability_id)
        if cap:
            cap.quality_score = cap.quality_score * 0.8 + quality * 0.2
            cap.reliability_score = cap.reliability_score * 0.8 + reliability * 0.2

    def get_popular(self, limit: int = 10) -> list[dict]:
        sorted_caps = sorted(self._capabilities.values(), key=lambda c: c.usage_count, reverse=True)
        return [{"id": c.id, "name": c.name, "usage": c.usage_count, "quality": round(c.quality_score, 1)} for c in sorted_caps[:limit]]

    def get_stats(self) -> dict:
        types = {}
        for c in self._capabilities.values():
            types[c.capability_type] = types.get(c.capability_type, 0) + 1
        return {"total": len(self._capabilities), "by_type": types}
