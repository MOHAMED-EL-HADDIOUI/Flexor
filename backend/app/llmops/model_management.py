"""Model Management — Registry, routing, capabilities, deployment, rollback."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ModelEntry:
    name: str
    provider: str
    model_id: str
    capabilities: list[str]
    stage: str = "production"
    metrics: dict[str, float] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ModelManagement:
    def __init__(self):
        self._models: dict[str, list[ModelEntry]] = {}
        self._routing_rules: list[dict] = []

    def register_model(self, name: str, provider: str, model_id: str, capabilities: list[str] | None = None) -> dict:
        if name not in self._models:
            self._models[name] = []
        entry = ModelEntry(name=name, provider=provider, model_id=model_id, capabilities=capabilities or [])
        self._models[name].append(entry)
        return {"name": name, "provider": provider, "model_id": model_id}

    def get_model(self, name: str) -> dict | None:
        versions = self._models.get(name, [])
        if not versions:
            return None
        prod = next((v for v in versions if v.stage == "production"), versions[-1])
        return {"name": prod.name, "provider": prod.provider, "model_id": prod.model_id, "capabilities": prod.capabilities, "stage": prod.stage}

    def promote_model(self, name: str, version_index: int) -> dict:
        versions = self._models.get(name, [])
        if version_index >= len(versions):
            return {"error": "Version not found"}
        for v in versions:
            v.stage = "archived"
        versions[version_index].stage = "production"
        return {"name": name, "promoted_to": "production"}

    def rollback_model(self, name: str, version_index: int) -> dict:
        return self.promote_model(name, version_index)

    def route_request(self, required_capabilities: list[str]) -> dict | None:
        for name, versions in self._models.items():
            prod = next((v for v in versions if v.stage == "production"), None)
            if prod and all(c in prod.capabilities for c in required_capabilities):
                return {"name": name, "provider": prod.provider, "model_id": prod.model_id}
        return None

    def list_models(self) -> list[dict]:
        return [{"name": name, "versions": len(versions), "provider": versions[-1].provider if versions else None} for name, versions in self._models.items()]

    def get_cost_tracking(self) -> dict:
        return {"total_models": len(self._models), "total_providers": len(set(v.provider for versions in self._models.values() for v in versions))}


model_management = ModelManagement()
