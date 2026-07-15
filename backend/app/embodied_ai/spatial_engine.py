"""Spatial Intelligence Engine — Understand locations, environments, physical contexts."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class SpatialContext:
    location_id: str
    location_type: str
    attributes: dict[str, Any]
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class SpatialIntelligenceEngine:
    def __init__(self):
        self._contexts: dict[str, SpatialContext] = {}

    def register_location(self, location_id: str, location_type: str, attributes: dict | None = None) -> SpatialContext:
        context = SpatialContext(location_id=location_id, location_type=location_type, attributes=attributes or {})
        self._contexts[location_id] = context
        return context

    def get_context(self, location_id: str) -> dict | None:
        context = self._contexts.get(location_id)
        if not context:
            return None
        return {"id": context.location_id, "type": context.location_type, "attributes": context.attributes}

    async def analyze_spatial(self, location_id: str, sensor_data: list[dict]) -> dict:
        context = self._contexts.get(location_id)
        if not context:
            return {"error": "Location not found"}

        return {
            "location": location_id,
            "type": context.location_type,
            "sensor_count": len(sensor_data),
            "environment_status": "normal",
        }

    def list_locations(self) -> list[dict]:
        return [{"id": c.location_id, "type": c.location_type} for c in self._contexts.values()]
