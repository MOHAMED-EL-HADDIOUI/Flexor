"""Discovery Coordinator — Manage discoveries, experiments, collaborations."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Discovery:
    id: str
    finding: str
    confidence: float
    collaborators: list[str]
    status: str = "validated"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DiscoveryCoordinator:
    def __init__(self):
        self._discoveries: list[Discovery] = []
        self._experiments: list[dict] = []
        self._counter = 0

    async def record_discovery(self, finding: str, confidence: float, collaborators: list[str]) -> dict:
        self._counter += 1
        discovery = Discovery(
            id=f"disc_{self._counter}",
            finding=finding,
            confidence=confidence,
            collaborators=collaborators,
        )
        self._discoveries.append(discovery)
        return {"discovery_id": discovery.id, "confidence": confidence, "collaborators": len(collaborators)}

    async def coordinate_experiment(self, hypothesis: str, participants: list[str]) -> dict:
        self._counter += 1
        experiment = {
            "id": f"exp_{self._counter}",
            "hypothesis": hypothesis,
            "participants": participants,
            "status": "running",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        self._experiments.append(experiment)
        return {"experiment_id": experiment["id"], "participants": len(participants)}

    def get_discoveries(self) -> list[dict]:
        return [{"id": d.id, "finding": d.finding, "confidence": d.confidence, "collaborators": len(d.collaborators)} for d in self._discoveries[-20:]]

    def get_experiments(self) -> list[dict]:
        return self._experiments[-20:]

    def get_stats(self) -> dict:
        return {"total_discoveries": len(self._discoveries), "total_experiments": len(self._experiments)}
