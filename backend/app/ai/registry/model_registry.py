"""Model Registry — Model versioning and management."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ModelVersion:
    name: str
    version: str
    provider: str
    model_id: str
    capabilities: list[str]
    metrics: dict[str, float] = field(default_factory=dict)
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ModelRegistry:
    def __init__(self):
        self._models: dict[str, list[ModelVersion]] = {}

    def register_model(self, name: str, provider: str, model_id: str, capabilities: list[str] | None = None) -> ModelVersion:
        if name not in self._models:
            self._models[name] = []
        version = f"v{len(self._models[name]) + 1}"
        model = ModelVersion(name=name, version=version, provider=provider, model_id=model_id, capabilities=capabilities or [])
        self._models[name].append(model)
        return model

    def get_model(self, name: str, version: str | None = None) -> dict | None:
        versions = self._models.get(name, [])
        if not versions:
            return None
        if version:
            for v in versions:
                if v.version == version:
                    return {"name": v.name, "version": v.version, "provider": v.provider, "model_id": v.model_id, "capabilities": v.capabilities}
        latest = versions[-1]
        return {"name": latest.name, "version": latest.version, "provider": latest.provider, "model_id": latest.model_id, "capabilities": latest.capabilities}

    def update_metrics(self, name: str, version: str, metrics: dict[str, float]):
        versions = self._models.get(name, [])
        for v in versions:
            if v.version == version:
                v.metrics.update(metrics)
                break

    def list_models(self) -> list[dict]:
        return [{"name": name, "versions": len(versions), "latest": versions[-1].version if versions else None, "provider": versions[-1].provider if versions else None} for name, versions in self._models.items()]

    def get_versions(self, name: str) -> list[dict]:
        return [{"version": v.version, "provider": v.provider, "model_id": v.model_id, "metrics": v.metrics} for v in self._models.get(name, [])]


model_registry = ModelRegistry()
