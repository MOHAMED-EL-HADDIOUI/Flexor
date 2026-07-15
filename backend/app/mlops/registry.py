"""Model Registry — ML lifecycle management."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ModelVersion:
    id: str
    name: str
    version: str
    status: str = "staged"  # staged, production, archived
    metrics: dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ModelRegistry:
    def __init__(self):
        self._models: dict[str, list[ModelVersion]] = {}

    def register(self, name: str, version: str, metrics: dict | None = None) -> ModelVersion:
        if name not in self._models:
            self._models[name] = []
        mv = ModelVersion(id=f"{name}_{version}", name=name, version=version, metrics=metrics or {})
        self._models[name].append(mv)
        return mv

    def promote(self, name: str, version: str):
        for mv in self._models.get(name, []):
            if mv.version == version:
                mv.status = "production"
            elif mv.status == "production":
                mv.status = "archived"

    def get_production(self, name: str) -> ModelVersion | None:
        for mv in self._models.get(name, []):
            if mv.status == "production":
                return mv
        return None

    def get_versions(self, name: str) -> list[dict]:
        return [{"version": mv.version, "status": mv.status, "metrics": mv.metrics, "created_at": mv.created_at.isoformat()} for mv in self._models.get(name, [])]

    def rollback(self, name: str, target_version: str):
        for mv in self._models.get(name, []):
            if mv.version == target_version:
                mv.status = "production"
            elif mv.status == "production":
                mv.status = "archived"
