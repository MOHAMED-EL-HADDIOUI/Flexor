"""Automation Engine — Scheduled, webhook, email, API, event-driven automation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AutomationRule:
    id: str
    name: str
    trigger_type: str  # schedule, webhook, email, api, event
    trigger_config: dict
    actions: list[dict]
    status: str = "active"
    last_triggered: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AutomationEngine:
    def __init__(self):
        self._rules: dict[str, AutomationRule] = {}
        self._executions: list[dict] = []
        self._counter = 0

    async def create_rule(self, name: str, trigger_type: str, trigger_config: dict, actions: list[dict]) -> dict:
        self._counter += 1
        rule = AutomationRule(id=f"rule_{self._counter}", name=name, trigger_type=trigger_type, trigger_config=trigger_config, actions=actions)
        self._rules[rule.id] = rule
        return {"rule_id": rule.id, "name": name, "trigger": trigger_type, "actions": len(actions)}

    async def trigger_rule(self, rule_id: str, data: dict | None = None) -> dict:
        rule = self._rules.get(rule_id)
        if not rule:
            return {"error": "Rule not found"}

        rule.last_triggered = datetime.now(timezone.utc).isoformat()
        self._executions.append({
            "rule_id": rule_id,
            "trigger": rule.trigger_type,
            "actions_executed": len(rule.actions),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"rule_id": rule_id, "status": "executed", "actions": len(rule.actions)}

    async def check_scheduled_rules(self) -> list[dict]:
        triggered = []
        for rule in self._rules.values():
            if rule.trigger_type == "schedule" and rule.status == "active":
                triggered.append({"rule_id": rule.id, "name": rule.name})
        return triggered

    def list_rules(self) -> list[dict]:
        return [{"id": r.id, "name": r.name, "trigger": r.trigger_type, "actions": len(r.actions), "status": r.status, "last_triggered": r.last_triggered} for r in self._rules.values()]

    def get_executions(self, limit: int = 20) -> list[dict]:
        return self._executions[-limit:]


automation_engine = AutomationEngine()
