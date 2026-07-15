"""Distributed Memory Fabric — Cross-node memory, shared knowledge, replication."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class MemoryEntry:
    id: str
    key: str
    value: Any
    node_id: str
    replicated: bool = False
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DistributedMemory:
    def __init__(self):
        self._store: dict[str, MemoryEntry] = {}
        self._replication_log: list[dict] = []
        self._counter = 0

    async def store(self, key: str, value: Any, node_id: str) -> str:
        self._counter += 1
        entry = MemoryEntry(id=f"mem_{self._counter}", key=key, value=value, node_id=node_id)
        self._store[key] = entry
        return entry.id

    async def retrieve(self, key: str) -> Any | None:
        entry = self._store.get(key)
        return entry.value if entry else None

    async def replicate(self, key: str, target_nodes: list[str]) -> dict:
        entry = self._store.get(key)
        if not entry:
            return {"error": "Key not found"}
        replicated = 0
        for node_id in target_nodes:
            self._replication_log.append({"key": key, "target": node_id, "timestamp": datetime.now(timezone.utc).isoformat()})
            replicated += 1
        entry.replicated = True
        return {"key": key, "replicated_to": replicated}

    async def sync_context(self, node_id: str, context: dict) -> dict:
        for key, value in context.items():
            full_key = f"{node_id}:{key}"
            self._store[full_key] = MemoryEntry(id=f"mem_{self._counter}", key=full_key, value=value, node_id=node_id)
            self._counter += 1
        return {"node_id": node_id, "synced": len(context)}

    def get_stats(self) -> dict:
        return {"total_entries": len(self._store), "replicated": len([e for e in self._store.values() if e.replicated])}
