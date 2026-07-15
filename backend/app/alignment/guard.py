"""Autonomous Action Guard — Validate every AI action before execution."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ActionValidation:
    action_id: str
    permitted: bool
    risk_level: str
    confidence: float
    reasons: list[str]


class AutonomousActionGuard:
    def __init__(self):
        self._validations: list[ActionValidation] = []
        self._blocked_actions: list[dict] = []
        self._counter = 0

    async def validate_action(self, action: dict, context: dict) -> dict:
        self._counter += 1
        issues = []
        risk_level = "low"

        if action.get("requires_admin", False) and not context.get("is_admin", False):
            issues.append("Admin permission required")
            risk_level = "high"

        if action.get("modifies_data", False) and not context.get("data_permission", False):
            issues.append("Data modification permission required")
            risk_level = "medium"

        if action.get("external_call", False) and not context.get("external_permission", False):
            issues.append("External call permission required")
            risk_level = "medium"

        if action.get("cost_estimate", 0) > 10:
            issues.append(f"High cost estimate: ${action.get('cost_estimate', 0)}")
            risk_level = "high"

        permitted = len(issues) == 0

        validation = ActionValidation(
            action_id=f"action_{self._counter}",
            permitted=permitted,
            risk_level=risk_level,
            confidence=min(0.95, 0.7 + len(context) * 0.03),
            reasons=issues,
        )
        self._validations.append(validation)

        if not permitted:
            self._blocked_actions.append({
                "action": action,
                "issues": issues,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })

        return {
            "permitted": permitted,
            "risk_level": risk_level,
            "issues": issues,
            "confidence": round(validation.confidence, 2),
        }

    def get_validations(self, limit: int = 20) -> list[dict]:
        return [{"id": v.action_id, "permitted": v.permitted, "risk": v.risk_level, "issues": v.reasons} for v in self._validations[-limit:]]

    def get_blocked_actions(self) -> list[dict]:
        return self._blocked_actions[-20:]
