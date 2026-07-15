"""Model Ecosystem Manager — Manage models, versions, capabilities, evaluations."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ModelRecord:
    id: str
    name: str
    version: str
    capabilities: list[str]
    performance: float = 0.0
    cost_per_inference: float = 0.0
    status: str = "active"
    registered_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ModelEcosystemManager:
    def __init__(self):
        self._models: dict[str, ModelRecord] = {}
        self._evaluations: list[dict] = []
        self._counter = 0

    def register_model(self, name: str, version: str, capabilities: list[str]) -> ModelRecord:
        self._counter += 1
        model = ModelRecord(id=f"model_{self._counter}", name=name, version=version, capabilities=capabilities)
        self._models[model.id] = model
        return model

    def update_model(self, model_id: str, performance: float, cost: float):
        model = self._models.get(model_id)
        if model:
            model.performance = performance
            model.cost_per_inference = cost

    async def evaluate_model(self, model_id: str, metrics: dict) -> dict:
        model = self._models.get(model_id)
        if not model:
            return {"error": "Model not found"}

        evaluation = {
            "model_id": model_id,
            "accuracy": metrics.get("accuracy", 0),
            "latency_ms": metrics.get("latency_ms", 0),
            "cost": metrics.get("cost", 0),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self._evaluations.append(evaluation)
        return evaluation

    def search_models(self, capability: str | None = None) -> list[dict]:
        models = list(self._models.values())
        if capability:
            models = [m for m in models if capability in m.capabilities]
        return [{"id": m.id, "name": m.name, "version": m.version, "performance": m.performance, "cost": m.cost_per_inference} for m in models]

    def get_best_model(self, capability: str) -> dict | None:
        candidates = [m for m in self._models.values() if capability in m.capabilities and m.status == "active"]
        if not candidates:
            return None
        best = max(candidates, key=lambda m: m.performance / max(m.cost_per_inference, 0.001))
        return {"id": best.id, "name": best.name, "performance": best.performance, "cost": best.cost_per_inference}

    def get_stats(self) -> dict:
        return {"total_models": len(self._models), "total_evaluations": len(self._evaluations)}
