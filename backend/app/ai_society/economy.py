"""Agent Economy Engine — Track agent contributions, reputation, value creation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AgentContribution:
    agent_id: str
    contribution_type: str
    value: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AgentEconomyEngine:
    def __init__(self):
        self._contributions: list[AgentContribution] = []
        self._reputation: dict[str, float] = {}
        self._value_created: dict[str, float] = {}

    def record_contribution(self, agent_id: str, contribution_type: str, value: float):
        contribution = AgentContribution(agent_id=agent_id, contribution_type=contribution_type, value=value)
        self._contributions.append(contribution)
        self._reputation[agent_id] = self._reputation.get(agent_id, 0) + value * 0.1
        self._value_created[agent_id] = self._value_created.get(agent_id, 0) + value

    def get_agent_economy(self, agent_id: str) -> dict:
        contributions = [c for c in self._contributions if c.agent_id == agent_id]
        return {
            "agent_id": agent_id,
            "total_contributions": len(contributions),
            "total_value": round(self._value_created.get(agent_id, 0), 2),
            "reputation": round(self._reputation.get(agent_id, 0), 3),
        }

    def get_top_agents(self, limit: int = 10) -> list[dict]:
        sorted_agents = sorted(self._reputation.items(), key=lambda x: x[1], reverse=True)
        return [{"agent_id": aid, "reputation": round(rep, 3), "value": round(self._value_created.get(aid, 0), 2)} for aid, rep in sorted_agents[:limit]]

    def get_economy_stats(self) -> dict:
        total_value = sum(self._value_created.values())
        return {"total_agents": len(self._reputation), "total_value_created": round(total_value, 2), "total_contributions": len(self._contributions)}
