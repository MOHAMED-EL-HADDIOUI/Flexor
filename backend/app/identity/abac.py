"""ABAC Service — Attribute-based access control."""
from dataclasses import dataclass
from typing import Any


@dataclass
class Policy:
    name: str
    effect: str  # allow, deny
    conditions: dict[str, Any]
    description: str = ""


class ABACService:
    def __init__(self):
        self._policies: list[Policy] = []
        self._user_attributes: dict[str, dict] = {}

    def create_policy(self, name: str, effect: str, conditions: dict[str, Any], description: str = "") -> Policy:
        policy = Policy(name=name, effect=effect, conditions=conditions, description=description)
        self._policies.append(policy)
        return policy

    def set_user_attributes(self, user_id: str, attributes: dict[str, Any]):
        self._user_attributes[user_id] = attributes

    def evaluate(self, user_id: str, resource: str, action: str) -> dict:
        user_attrs = self._user_attributes.get(user_id, {})
        for policy in self._policies:
            if self._match_conditions(policy.conditions, user_attrs, resource, action):
                return {"allowed": policy.effect == "allow", "policy": policy.name, "effect": policy.effect}
        return {"allowed": False, "policy": "default_deny", "effect": "deny"}

    def _match_conditions(self, conditions: dict, user_attrs: dict, resource: str, action: str) -> bool:
        if "resource" in conditions and conditions["resource"] != resource:
            return False
        if "action" in conditions and conditions["action"] != action:
            return False
        for key, value in conditions.items():
            if key not in ("resource", "action") and user_attrs.get(key) != value:
                return False
        return True

    def list_policies(self) -> list[dict]:
        return [{"name": p.name, "effect": p.effect, "description": p.description} for p in self._policies]
