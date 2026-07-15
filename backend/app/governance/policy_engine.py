"""AI Policy Engine — Rules for allowed models, data access, safety."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Policy:
    id: str
    name: str
    rules: dict[str, Any]
    enabled: bool = True


class AIPolicyEngine:
    def __init__(self):
        self._policies: dict[str, Policy] = {
            "default": Policy(id="default", name="Default Policy", rules={
                "allowed_models": ["nvidia", "openai", "ollama", "local"],
                "max_tokens": 4096,
                "require_explanation": True,
                "safety_check": True,
                "data_retention_days": 90,
            }),
        }

    def get_policy(self, policy_id: str = "default") -> Policy | None:
        return self._policies.get(policy_id)

    def add_policy(self, policy_id: str, name: str, rules: dict[str, Any]):
        self._policies[policy_id] = Policy(id=policy_id, name=name, rules=rules)

    def check_compliance(self, action: dict, policy_id: str = "default") -> dict:
        policy = self._policies.get(policy_id)
        if not policy:
            return {"compliant": False, "reason": "Policy not found"}

        rules = policy.rules
        issues = []

        if "model" in action and action["model"] not in rules.get("allowed_models", []):
            issues.append(f"Model '{action['model']}' not in allowed list")

        if "tokens" in action and action["tokens"] > rules.get("max_tokens", 4096):
            issues.append(f"Token limit exceeded: {action['tokens']} > {rules.get('max_tokens')}")

        return {"compliant": len(issues) == 0, "issues": issues}

    def list_policies(self) -> list[dict]:
        return [{"id": p.id, "name": p.name, "enabled": p.enabled} for p in self._policies.values()]
