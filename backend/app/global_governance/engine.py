"""Governance Engine — Manage AI policies, ethical rules, compliance."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Policy:
    id: str
    name: str
    rules: dict[str, Any]
    scope: str  # global, org, agent
    enabled: bool = True
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class GovernanceEngine:
    def __init__(self):
        self._policies: dict[str, Policy] = {}
        self._audit_log: list[dict] = []
        self._counter = 0

    def create_policy(self, name: str, rules: dict[str, Any], scope: str = "global") -> Policy:
        self._counter += 1
        policy = Policy(id=f"pol_{self._counter}", name=name, rules=rules, scope=scope)
        self._policies[policy.id] = policy
        return policy

    def update_policy(self, policy_id: str, rules: dict[str, Any]):
        policy = self._policies.get(policy_id)
        if policy:
            policy.rules.update(rules)

    def check_compliance(self, action: dict, scope: str = "global") -> dict:
        issues = []
        for policy in self._policies.values():
            if policy.scope == scope or policy.scope == "global":
                if not policy.enabled:
                    continue
                for rule_key, rule_value in policy.rules.items():
                    if rule_key in action and action[rule_key] != rule_value:
                        issues.append(f"Violates policy '{policy.name}': {rule_key}")

        compliant = len(issues) == 0
        self._audit_log.append({
            "action": action,
            "compliant": compliant,
            "issues": issues,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"compliant": compliant, "issues": issues}

    def get_policies(self) -> list[dict]:
        return [{"id": p.id, "name": p.name, "scope": p.scope, "enabled": p.enabled} for p in self._policies.values()]

    def get_audit_log(self, limit: int = 20) -> list[dict]:
        return self._audit_log[-limit:]

    def get_stats(self) -> dict:
        return {"total_policies": len(self._policies), "total_audits": len(self._audit_log)}
