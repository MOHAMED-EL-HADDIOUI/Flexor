"""AI Executive Council — CEO, CTO, CFO, Research Director, Operations agents."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ExecutiveAgent:
    id: str
    role: str
    name: str
    capabilities: list[str]
    decisions: list[dict] = field(default_factory=list)
    status: str = "active"


class AIExecutiveCouncil:
    def __init__(self):
        self._agents: dict[str, ExecutiveAgent] = {}
        self._meetings: list[dict] = []
        self._counter = 0

    def create_agent(self, role: str, name: str, capabilities: list[str]) -> ExecutiveAgent:
        self._counter += 1
        agent = ExecutiveAgent(id=f"exec_{self._counter}", role=role, name=name, capabilities=capabilities)
        self._agents[agent.id] = agent
        return agent

    async def convene_meeting(self, topic: str, agenda: list[str]) -> dict:
        self._counter += 1
        participants = list(self._agents.keys())

        decisions = []
        for agent_id in participants:
            agent = self._agents[agent_id]
            decision = {
                "agent": agent.name,
                "role": agent.role,
                "recommendation": f"{agent.role} recommends proceeding with {topic}",
                "confidence": 0.8,
            }
            decisions.append(decision)
            agent.decisions.append(decision)

        meeting = {
            "id": f"meeting_{self._counter}",
            "topic": topic,
            "participants": len(participants),
            "decisions": decisions,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self._meetings.append(meeting)

        return {"meeting_id": meeting["id"], "topic": topic, "decisions": len(decisions)}

    async def strategic_decision(self, decision: dict) -> dict:
        votes = []
        for agent in self._agents.values():
            vote = {"agent": agent.name, "role": agent.role, "support": True, "confidence": 0.8}
            votes.append(vote)

        return {
            "decision": decision.get("description"),
            "votes": votes,
            "outcome": "approved",
            "support_rate": round(sum(1 for v in votes if v["support"]) / max(len(votes), 1) * 100, 1),
        }

    async def resource_allocation(self, resources: dict) -> dict:
        allocations = {}
        for agent in self._agents.values():
            allocations[agent.role] = {
                "budget": resources.get("total_budget", 10000) / max(len(self._agents), 1),
                "compute": resources.get("total_compute", 100) / max(len(self._agents), 1),
            }
        return {"allocations": allocations}

    def list_agents(self) -> list[dict]:
        return [{"id": a.id, "role": a.role, "name": a.name, "decisions": len(a.decisions)} for a in self._agents.values()]

    def get_meetings(self) -> list[dict]:
        return [{"id": m["id"], "topic": m["topic"], "decisions": len(m["decisions"])} for m in self._meetings[-20:]]
