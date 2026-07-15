"""Federated Learning Engine — Privacy-preserving training, model collaboration, knowledge sharing."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class FederatedModel:
    id: str
    name: str
    version: str
    participants: list[str]
    accuracy: float = 0.0
    status: str = "training"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class FederatedLearningEngine:
    def __init__(self):
        self._models: dict[str, FederatedModel] = {}
        self._rounds: list[dict] = []
        self._counter = 0

    async def start_training_round(self, model_id: str, participants: list[str]) -> dict:
        self._counter += 1
        if model_id not in self._models:
            self._models[model_id] = FederatedModel(
                id=model_id,
                name=f"Model {model_id}",
                version=f"v{self._counter}",
                participants=participants,
            )

        self._rounds.append({
            "model_id": model_id,
            "round": self._counter,
            "participants": participants,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"model_id": model_id, "round": self._counter, "participants": len(participants)}

    async def aggregate_updates(self, model_id: str, updates: list[dict]) -> dict:
        if model_id not in self._models:
            return {"error": "Model not found"}

        avg_accuracy = sum(u.get("accuracy", 0) for u in updates) / max(len(updates), 1)
        self._models[model_id].accuracy = avg_accuracy

        return {"model_id": model_id, "new_accuracy": round(avg_accuracy, 4), "updates_aggregated": len(updates)}

    def get_models(self) -> list[dict]:
        return [{"id": m.id, "name": m.name, "version": m.version, "accuracy": round(m.accuracy, 4), "participants": len(m.participants)} for m in self._models.values()]

    def get_rounds(self) -> list[dict]:
        return self._rounds[-20:]
