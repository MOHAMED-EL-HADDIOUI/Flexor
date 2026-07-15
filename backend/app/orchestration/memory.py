"""Agent Memory — Long-term, semantic, and episodic memory for agents."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class MemoryEntry:
    id: str
    memory_type: str  # long_term, semantic, episodic
    content: dict[str, Any]
    importance: float = 0.5
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    last_accessed: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    access_count: int = 0


class AgentMemory:
    def __init__(self):
        self._memories: dict[str, list[MemoryEntry]] = {}
        self._counter = 0

    def store(self, agent_id: str, memory_type: str, content: dict[str, Any], importance: float = 0.5):
        if agent_id not in self._memories:
            self._memories[agent_id] = []
        self._counter += 1
        entry = MemoryEntry(id=f"mem_{self._counter}", memory_type=memory_type, content=content, importance=importance)
        self._memories[agent_id].append(entry)

    def retrieve(self, agent_id: str, memory_type: str | None = None, limit: int = 10) -> list[dict]:
        memories = self._memories.get(agent_id, [])
        if memory_type:
            memories = [m for m in memories if m.memory_type == memory_type]
        memories.sort(key=lambda m: m.importance * (1 + m.access_count * 0.1), reverse=True)
        for m in memories[:limit]:
            m.access_count += 1
            m.last_accessed = datetime.now(timezone.utc)
        return [{"id": m.id, "type": m.memory_type, "content": m.content, "importance": m.importance} for m in memories[:limit]]

    def get_stats(self, agent_id: str) -> dict:
        memories = self._memories.get(agent_id, [])
        types = {}
        for m in memories:
            types[m.memory_type] = types.get(m.memory_type, 0) + 1
        return {"total": len(memories), "by_type": types}

    def forget(self, agent_id: str, memory_id: str):
        if agent_id in self._memories:
            self._memories[agent_id] = [m for m in self._memories[agent_id] if m.id != memory_id]
