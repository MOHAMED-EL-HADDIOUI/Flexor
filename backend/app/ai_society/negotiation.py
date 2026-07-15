"""Agent Negotiation Engine — Multi-agent negotiation, resource allocation, task contracts."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Negotiation:
    id: str
    topic: str
    participants: list[str]
    proposals: list[dict]
    outcome: dict = field(default_factory=dict)
    status: str = "active"


class AgentNegotiationEngine:
    def __init__(self):
        self._negotiations: list[Negotiation] = []
        self._contracts: list[dict] = []
        self._counter = 0

    async def start_negotiation(self, topic: str, participants: list[str], initial_proposal: dict) -> dict:
        self._counter += 1
        negotiation = Negotiation(
            id=f"neg_{self._counter}",
            topic=topic,
            participants=participants,
            proposals=[initial_proposal],
        )
        self._negotiations.append(negotiation)

        return {"negotiation_id": negotiation.id, "topic": topic, "participants": participants}

    async def submit_proposal(self, negotiation_id: str, agent_id: str, proposal: dict) -> dict:
        negotiation = next((n for n in self._negotiations if n.id == negotiation_id), None)
        if not negotiation:
            return {"error": "Negotiation not found"}

        proposal["agent_id"] = agent_id
        proposal["timestamp"] = datetime.now(timezone.utc).isoformat()
        negotiation.proposals.append(proposal)

        return {"proposal_accepted": True, "total_proposals": len(negotiation.proposals)}

    async def reach_agreement(self, negotiation_id: str) -> dict:
        negotiation = next((n for n in self._negotiations if n.id == negotiation_id), None)
        if not negotiation:
            return {"error": "Negotiation not found"}

        best_proposal = max(negotiation.proposals, key=lambda p: p.get("score", 0))
        negotiation.outcome = best_proposal
        negotiation.status = "completed"

        contract = {
            "negotiation_id": negotiation_id,
            "agreement": best_proposal,
            "participants": negotiation.participants,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self._contracts.append(contract)

        return {"agreement": best_proposal, "status": "completed"}

    def get_negotiations(self) -> list[dict]:
        return [{"id": n.id, "topic": n.topic, "status": n.status, "proposals": len(n.proposals)} for n in self._negotiations[-20:]]

    def get_contracts(self) -> list[dict]:
        return self._contracts[-20:]
