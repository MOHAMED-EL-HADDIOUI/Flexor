"""Embedding Registry — Embedding model management."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class EmbeddingModel:
    name: str
    provider: str
    model_id: str
    dimension: int
    metrics: dict[str, float] = field(default_factory=dict)
    status: str = "active"


class EmbeddingRegistry:
    def __init__(self):
        self._models: dict[str, EmbeddingModel] = {}

    def register_model(self, name: str, provider: str, model_id: str, dimension: int) -> EmbeddingModel:
        model = EmbeddingModel(name=name, provider=provider, model_id=model_id, dimension=dimension)
        self._models[name] = model
        return model

    def get_model(self, name: str) -> dict | None:
        model = self._models.get(name)
        if not model:
            return None
        return {"name": model.name, "provider": model.provider, "model_id": model.model_id, "dimension": model.dimension}

    def get_by_dimension(self, dimension: int) -> list[dict]:
        return [{"name": m.name, "provider": m.provider, "model_id": m.model_id} for m in self._models.values() if m.dimension == dimension]

    def list_models(self) -> list[dict]:
        return [{"name": m.name, "provider": m.provider, "dimension": m.dimension} for m in self._models.values()]


embedding_registry = EmbeddingRegistry()
