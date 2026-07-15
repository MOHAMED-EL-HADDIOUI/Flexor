"""Capability Genesis Engine — Create new AI capabilities, services, modules."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class NewCapability:
    id: str
    name: str
    capability_type: str
    description: str
    status: str = "created"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CapabilityGenesisEngine:
    def __init__(self):
        self._capabilities: list[NewCapability] = []
        self._counter = 0

    async def create_capability(self, name: str, capability_type: str, description: str) -> dict:
        self._counter += 1
        capability = NewCapability(
            id=f"cap_{self._counter}",
            name=name,
            capability_type=capability_type,
            description=description,
        )
        self._capabilities.append(capability)
        return {"capability_id": capability.id, "name": name, "type": capability_type}

    async def evolve_capability(self, capability_id: str, enhancements: list[str]) -> dict:
        capability = next((c for c in self._capabilities if c.id == capability_id), None)
        if not capability:
            return {"error": "Capability not found"}

        capability.status = "evolved"
        return {"capability_id": capability_id, "enhancements": enhancements, "status": "evolved"}

    async def discover_needs(self, current_capabilities: list[str], required: list[str]) -> list[dict]:
        gaps = []
        for req in required:
            if req not in current_capabilities:
                gaps.append({"capability": req, "priority": "high", "description": f"Missing capability: {req}"})
        return gaps

    def get_capabilities(self) -> list[dict]:
        return [{"id": c.id, "name": c.name, "type": c.capability_type, "status": c.status} for c in self._capabilities[-20:]]
