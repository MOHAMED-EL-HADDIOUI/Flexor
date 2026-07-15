"""Institutional Intelligence — Manage institutional memory, goals, agents."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class InstitutionalMemory:
    institution_id: str
    memories: list[dict] = field(default_factory=list)
    goals: list[dict] = field(default_factory=list)
    agents: list[str] = field(default_factory=list)


class InstitutionalIntelligence:
    def __init__(self):
        self._memories: dict[str, InstitutionalMemory] = {}

    def get_or_create(self, institution_id: str) -> InstitutionalMemory:
        if institution_id not in self._memories:
            self._memories[institution_id] = InstitutionalMemory(institution_id=institution_id)
        return self._memories[institution_id]

    async def store_memory(self, institution_id: str, memory: dict):
        mem = self.get_or_create(institution_id)
        memory["timestamp"] = datetime.now(timezone.utc).isoformat()
        mem.memories.append(memory)

    async def set_goals(self, institution_id: str, goals: list[dict]):
        mem = self.get_or_create(institution_id)
        mem.goals = goals

    async def add_agent(self, institution_id: str, agent_id: str):
        mem = self.get_or_create(institution_id)
        if agent_id not in mem.agents:
            mem.agents.append(agent_id)

    async def get_memory(self, institution_id: str, limit: int = 20) -> list[dict]:
        mem = self.get_or_create(institution_id)
        return mem.memories[-limit:]

    async def get_goals(self, institution_id: str) -> list[dict]:
        mem = self.get_or_create(institution_id)
        return mem.goals

    async def get_agents(self, institution_id: str) -> list[str]:
        mem = self.get_or_create(institution_id)
        return mem.agents

    def get_stats(self) -> dict:
        total_memories = sum(len(m.memories) for m in self._memories.values())
        return {"total_institutions": len(self._memories), "total_memories": total_memories}
