"""Fleet Manager — Monitor and manage agent fleets."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class FleetAgent:
    id: str
    name: str
    agent_type: str
    status: str  # active, idle, failed
    node_id: str
    last_heartbeat: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class FleetManager:
    def __init__(self):
        self._agents: dict[str, FleetAgent] = {}
        self._counter = 0

    def register_agent(self, name: str, agent_type: str, node_id: str) -> dict:
        self._counter += 1
        agent = FleetAgent(id=f"fleet_{self._counter}", name=name, agent_type=agent_type, node_id=node_id)
        self._agents[agent.id] = agent
        return {"agent_id": agent.id, "name": name, "type": agent_type, "node": node_id}

    def heartbeat(self, agent_id: str) -> dict:
        agent = self._agents.get(agent_id)
        if agent:
            agent.last_heartbeat = datetime.now(timezone.utc)
            agent.status = "active"
            return {"agent_id": agent_id, "status": "active"}
        return {"error": "Agent not found"}

    def get_fleet_status(self) -> dict:
        statuses = {}
        for agent in self._agents.values():
            statuses[agent.status] = statuses.get(agent.status, 0) + 1
        return {"total_agents": len(self._agents), "by_status": statuses}

    def list_agents(self, status: str | None = None) -> list[dict]:
        agents = list(self._agents.values())
        if status:
            agents = [a for a in agents if a.status == status]
        return [{"id": a.id, "name": a.name, "type": a.agent_type, "node": a.node_id, "status": a.status} for a in agents]

    def get_fleet_health(self) -> dict:
        total = len(self._agents)
        active = len([a for a in self._agents.values() if a.status == "active"])
        return {"total": total, "active": active, "health": round(active / max(total, 1) * 100, 1)}
