"""Agent Lifecycle Manager — Manage creation, evolution, retirement, migration."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AgentLifecycle:
    agent_id: str
    stage: str  # created, evolving, mature, retiring, retired
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    last_updated: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    capabilities: list[str] = field(default_factory=list)
    performance: float = 0.0


class AgentLifecycleManager:
    def __init__(self):
        self._agents: dict[str, AgentLifecycle] = {}
        self._events: list[dict] = []

    async def create_agent(self, agent_id: str, capabilities: list[str]) -> dict:
        lifecycle = AgentLifecycle(agent_id=agent_id, stage="created", capabilities=capabilities)
        self._agents[agent_id] = lifecycle
        self._events.append({"agent_id": agent_id, "event": "created", "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"agent_id": agent_id, "stage": "created", "capabilities": capabilities}

    async def evolve_agent(self, agent_id: str, new_capabilities: list[str]) -> dict:
        agent = self._agents.get(agent_id)
        if not agent:
            return {"error": "Agent not found"}

        agent.capabilities.extend(new_capabilities)
        agent.stage = "evolving"
        agent.last_updated = datetime.now(timezone.utc)
        self._events.append({"agent_id": agent_id, "event": "evolved", "new_capabilities": new_capabilities, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"agent_id": agent_id, "stage": agent.stage, "total_capabilities": len(agent.capabilities)}

    async def retire_agent(self, agent_id: str, reason: str) -> dict:
        agent = self._agents.get(agent_id)
        if not agent:
            return {"error": "Agent not found"}

        agent.stage = "retired"
        agent.last_updated = datetime.now(timezone.utc)
        self._events.append({"agent_id": agent_id, "event": "retired", "reason": reason, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"agent_id": agent_id, "stage": "retired"}

    async def migrate_agent(self, agent_id: str, target_system: str) -> dict:
        agent = self._agents.get(agent_id)
        if not agent:
            return {"error": "Agent not found"}

        self._events.append({"agent_id": agent_id, "event": "migrated", "target": target_system, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"agent_id": agent_id, "migrated_to": target_system, "status": "migrated"}

    def list_agents(self, stage: str | None = None) -> list[dict]:
        agents = list(self._agents.values())
        if stage:
            agents = [a for a in agents if a.stage == stage]
        return [{"id": a.agent_id, "stage": a.stage, "capabilities": len(a.capabilities), "performance": a.performance} for a in agents]

    def get_events(self, limit: int = 20) -> list[dict]:
        return self._events[-limit:]

    def get_stats(self) -> dict:
        stages = {}
        for a in self._agents.values():
            stages[a.stage] = stages.get(a.stage, 0) + 1
        return {"total_agents": len(self._agents), "by_stage": stages}
