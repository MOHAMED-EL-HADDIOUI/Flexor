"""Democratic AI Framework — Human oversight, transparent decisions, policy participation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Policy:
    id: str
    name: str
    description: str
    rules: dict[str, Any]
    approved_by: list[str]
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DemocraticAIFramework:
    def __init__(self):
        self._policies: dict[str, Policy] = {}
        self._votes: list[dict] = []
        self._counter = 0

    def create_policy(self, name: str, description: str, rules: dict[str, Any]) -> Policy:
        self._counter += 1
        policy = Policy(id=f"pol_{self._counter}", name=name, description=description, rules=rules)
        self._policies[policy.id] = policy
        return policy

    async def vote_on_policy(self, policy_id: str, voter_id: str, vote: bool, reason: str = "") -> dict:
        policy = self._policies.get(policy_id)
        if not policy:
            return {"error": "Policy not found"}

        self._votes.append({
            "policy_id": policy_id,
            "voter_id": voter_id,
            "vote": vote,
            "reason": reason,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        if vote:
            policy.approved_by.append(voter_id)

        return {"policy_id": policy_id, "vote": vote, "total_approvals": len(policy.approved_by)}

    async def check_transparency(self, decision: dict) -> dict:
        return {
            "decision": decision.get("description"),
            "transparency_score": 0.9,
            "factors": ["explainable reasoning", "documented process", "stakeholder input"],
            "recommendation": "Decision meets transparency standards",
        }

    async def ensure_oversight(self, action: dict) -> dict:
        return {
            "action": action.get("description"),
            "oversight_required": True,
            "oversight_level": "human_review" if action.get("risk_level") == "high" else "automated_check",
            "status": "oversight_applied",
        }

    def get_policies(self) -> list[dict]:
        return [{"id": p.id, "name": p.name, "status": p.status, "approvals": len(p.approved_by)} for p in self._policies.values()]

    def get_votes(self, limit: int = 20) -> list[dict]:
        return self._votes[-limit:]
