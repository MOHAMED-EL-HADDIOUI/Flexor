"""Agent Government — Agent rules, permissions, responsibilities, conflict resolution."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AgentRule:
    id: str
    rule_type: str
    description: str
    scope: str  # global, org, agent
    enforced: bool = True


@dataclass
class AgentPermit:
    agent_id: str
    permissions: list[str]
    restrictions: list[str]
    granted_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AgentGovernment:
    def __init__(self):
        self._rules: list[AgentRule] = []
        self._permits: dict[str, AgentPermit] = {}
        self._conflicts: list[dict] = []
        self._counter = 0

    def create_rule(self, rule_type: str, description: str, scope: str = "global") -> AgentRule:
        self._counter += 1
        rule = AgentRule(id=f"rule_{self._counter}", rule_type=rule_type, description=description, scope=scope)
        self._rules.append(rule)
        return rule

    def grant_permit(self, agent_id: str, permissions: list[str], restrictions: list[str] | None = None):
        self._permits[agent_id] = AgentPermit(agent_id=agent_id, permissions=permissions, restrictions=restrictions or [])

    def check_permission(self, agent_id: str, permission: str) -> bool:
        permit = self._permits.get(agent_id)
        if not permit:
            return False
        return permission in permit.permissions and permission not in permit.restrictions

    async def resolve_conflict(self, agents: list[str], conflict: dict) -> dict:
        resolution = {
            "conflict_type": conflict.get("type", "unknown"),
            "agents_involved": agents,
            "resolution": "priority_based",
            "winner": agents[0] if agents else None,
        }
        self._conflicts.append({**resolution, "timestamp": datetime.now(timezone.utc).isoformat()})
        return resolution

    def get_rules(self) -> list[dict]:
        return [{"id": r.id, "type": r.rule_type, "description": r.description, "scope": r.scope} for r in self._rules]

    def get_conflicts(self) -> list[dict]:
        return self._conflicts[-20:]

    def get_stats(self) -> dict:
        return {"total_rules": len(self._rules), "total_permits": len(self._permits), "total_conflicts": len(self._conflicts)}
