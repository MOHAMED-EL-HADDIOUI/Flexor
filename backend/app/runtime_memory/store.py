"""Runtime Memory — Shared memory, temporary context, decision log, reasoning trace."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class MemoryEntry:
    id: str
    memory_type: str  # shared, temporary, decision, reasoning, artifact
    content: dict
    agent_id: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class RuntimeMemory:
    def __init__(self):
        self._entries: list[MemoryEntry] = []
        self._artifacts: dict[str, dict] = {}
        self._counter = 0

    async def store(self, memory_type: str, content: dict, agent_id: str) -> str:
        self._counter += 1
        entry = MemoryEntry(id=f"mem_{self._counter}", memory_type=memory_type, content=content, agent_id=agent_id)
        self._entries.append(entry)
        return entry.id

    async def retrieve(self, memory_type: str | None = None, agent_id: str | None = None, limit: int = 20) -> list[dict]:
        entries = self._entries
        if memory_type:
            entries = [e for e in entries if e.memory_type == memory_type]
        if agent_id:
            entries = [e for e in entries if e.agent_id == agent_id]
        entries.sort(key=lambda e: e.created_at, reverse=True)
        return [{"id": e.id, "type": e.memory_type, "content": e.content, "agent_id": e.agent_id} for e in entries[-limit:]]

    async def store_artifact(self, artifact_id: str, data: dict):
        self._artifacts[artifact_id] = data

    async def get_artifact(self, artifact_id: str) -> dict | None:
        return self._artifacts.get(artifact_id)

    async def get_reasoning_trace(self, agent_id: str) -> list[dict]:
        entries = [e for e in self._entries if e.memory_type == "reasoning" and e.agent_id == agent_id]
        return [{"id": e.id, "content": e.content, "timestamp": e.created_at.isoformat()} for e in entries[-20:]]

    async def get_decision_log(self, agent_id: str) -> list[dict]:
        entries = [e for e in self._entries if e.memory_type == "decision" and e.agent_id == agent_id]
        return [{"id": e.id, "content": e.content, "timestamp": e.created_at.isoformat()} for e in entries[-20:]]


runtime_memory = RuntimeMemory()
