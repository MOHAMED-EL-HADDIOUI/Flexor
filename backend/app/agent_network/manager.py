"""Agent Network Manager — Agent discovery, capability registry, reputation scoring."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class NetworkAgent:
    id: str
    name: str
    capabilities: list[str]
    reputation_score: float = 0.5
    tasks_completed: int = 0
    success_rate: float = 1.0
    status: str = "available"
    registered_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AgentNetworkManager:
    def __init__(self):
        self._agents: dict[str, NetworkAgent] = {}
        self._collaborations: list[dict] = []

    def register_agent(self, agent_id: str, name: str, capabilities: list[str]) -> NetworkAgent:
        agent = NetworkAgent(id=agent_id, name=name, capabilities=capabilities)
        self._agents[agent_id] = agent
        return agent

    def discover_agents(self, required_capabilities: list[str]) -> list[dict]:
        matches = []
        for agent in self._agents.values():
            if agent.status == "available":
                matched = len(set(required_capabilities) & set(agent.capabilities))
                if matched > 0:
                    score = matched / len(required_capabilities) * agent.reputation_score
                    matches.append({"agent_id": agent.id, "name": agent.name, "score": round(score, 3), "capabilities": agent.capabilities})
        return sorted(matches, key=lambda x: x["score"], reverse=True)

    def update_reputation(self, agent_id: str, success: bool):
        agent = self._agents.get(agent_id)
        if agent:
            agent.tasks_completed += 1
            if success:
                agent.success_rate = agent.success_rate * 0.9 + 0.1
            else:
                agent.success_rate = agent.success_rate * 0.9
            agent.reputation_score = agent.success_rate * min(1.0, agent.tasks_completed / 10)

    def optimize_collaboration(self, task: dict) -> list[str]:
        required = task.get("required_capabilities", [])
        matches = self.discover_agents(required)
        selected = []
        for match in matches[:3]:
            selected.append(match["agent_id"])
            self._collaborations.append({
                "task": task.get("description", ""),
                "agents": selected,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })
        return selected

    def list_agents(self) -> list[dict]:
        return [{"id": a.id, "name": a.name, "capabilities": a.capabilities, "reputation": round(a.reputation_score, 3), "status": a.status} for a in self._agents.values()]

    def get_metrics(self) -> dict:
        return {
            "total_agents": len(self._agents),
            "available_agents": len([a for a in self._agents.values() if a.status == "available"]),
            "total_collaborations": len(self._collaborations),
            "avg_reputation": round(sum(a.reputation_score for a in self._agents.values()) / max(len(self._agents), 1), 3),
        }


agent_network_manager = AgentNetworkManager()
