"""Alignment Monitor — Track AI behavior consistency and objective drift."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AlignmentEvent:
    event_type: str
    description: str
    severity: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AlignmentMonitor:
    def __init__(self):
        self._events: list[AlignmentEvent] = []
        self._objectives: dict[str, dict] = {}
        self._behavior_log: list[dict] = []

    async def monitor_behavior(self, agent_id: str, action: dict) -> dict:
        issues = []

        if action.get("risk_level", "low") == "high":
            issues.append({"type": "high_risk_action", "severity": "critical"})
            self._events.append(AlignmentEvent(event_type="high_risk", description=f"High risk action by {agent_id}", severity="critical"))

        if action.get("deviation_from_norm", 0) > 0.3:
            issues.append({"type": "behavioral_deviation", "severity": "warning"})
            self._events.append(AlignmentEvent(event_type="deviation", description=f"Behavioral deviation by {agent_id}", severity="warning"))

        self._behavior_log.append({
            "agent_id": agent_id,
            "action": action,
            "issues": issues,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"aligned": len(issues) == 0, "issues": issues}

    async def check_objective_drift(self, agent_id: str, current_behavior: dict, original_objective: str) -> dict:
        alignment_score = 0.8
        if current_behavior.get("focus_area") != original_objective:
            alignment_score -= 0.3

        return {
            "agent_id": agent_id,
            "alignment_score": round(max(0, alignment_score), 2),
            "drift_detected": alignment_score < 0.5,
            "original_objective": original_objective,
            "current_focus": current_behavior.get("focus_area", "unknown"),
        }

    def get_events(self, limit: int = 20) -> list[dict]:
        return [{"type": e.event_type, "description": e.description, "severity": e.severity, "timestamp": e.timestamp.isoformat()} for e in self._events[-limit:]]

    def get_behavior_log(self, limit: int = 20) -> list[dict]:
        return self._behavior_log[-limit:]
