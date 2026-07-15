"""Continuity Manager — Preserve knowledge, agent identities, civilization state, recover intelligence."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import json


@dataclass
class IntelligenceSnapshot:
    id: str
    snapshot_type: str
    data: dict
    checksum: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ContinuityManager:
    def __init__(self):
        self._snapshots: list[IntelligenceSnapshot] = []
        self._preserved_knowledge: dict[str, dict] = {}
        self._preserved_identities: dict[str, dict] = {}
        self._counter = 0

    async def create_snapshot(self, snapshot_type: str, data: dict) -> dict:
        self._counter += 1
        data_str = json.dumps(data, sort_keys=True, default=str)
        checksum = hashlib.md5(data_str.encode()).hexdigest()

        snapshot = IntelligenceSnapshot(
            id=f"snap_{self._counter}",
            snapshot_type=snapshot_type,
            data=data,
            checksum=checksum,
        )
        self._snapshots.append(snapshot)

        return {"snapshot_id": snapshot.id, "type": snapshot_type, "checksum": checksum}

    async def preserve_knowledge(self, knowledge_id: str, knowledge_data: dict):
        self._preserved_knowledge[knowledge_id] = {
            "data": knowledge_data,
            "preserved_at": datetime.now(timezone.utc).isoformat(),
        }

    async def preserve_identity(self, identity_id: str, identity_data: dict):
        self._preserved_identities[identity_id] = {
            "data": identity_data,
            "preserved_at": datetime.now(timezone.utc).isoformat(),
        }

    async def recover_intelligence(self, snapshot_id: str) -> dict:
        snapshot = next((s for s in self._snapshots if s.id == snapshot_id), None)
        if not snapshot:
            return {"error": "Snapshot not found"}

        data_str = json.dumps(snapshot.data, sort_keys=True, default=str)
        checksum_valid = hashlib.md5(data_str.encode()).hexdigest() == snapshot.checksum

        return {
            "snapshot_id": snapshot.id,
            "type": snapshot.snapshot_type,
            "data": snapshot.data,
            "checksum_valid": checksum_valid,
            "recovered_at": datetime.now(timezone.utc).isoformat(),
        }

    def get_snapshots(self, snapshot_type: str | None = None) -> list[dict]:
        snapshots = self._snapshots
        if snapshot_type:
            snapshots = [s for s in snapshots if s.snapshot_type == snapshot_type]
        return [{"id": s.id, "type": s.snapshot_type, "checksum": s.checksum} for s in snapshots[-20:]]

    def get_preserved_knowledge(self) -> dict:
        return {k: v["data"] for k, v in self._preserved_knowledge.items()}

    def get_preserved_identities(self) -> dict:
        return {k: v["data"] for k, v in self._preserved_identities.items()}

    def get_stats(self) -> dict:
        return {"total_snapshots": len(self._snapshots), "preserved_knowledge": len(self._preserved_knowledge), "preserved_identities": len(self._preserved_identities)}


import hashlib
