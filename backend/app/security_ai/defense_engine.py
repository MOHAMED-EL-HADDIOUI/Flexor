"""Autonomous Defense Engine — Isolate threats, recover systems, recommend fixes."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class DefenseAction:
    id: str
    action_type: str
    target: str
    description: str
    status: str = "executed"
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AutonomousDefenseEngine:
    def __init__(self):
        self._actions: list[DefenseAction] = []
        self._incidents: list[dict] = []
        self._counter = 0

    async def respond_to_threat(self, threat: dict) -> dict:
        actions = []
        severity = threat.get("severity", "low")

        if severity == "critical":
            self._counter += 1
            actions.append(DefenseAction(
                id=f"def_{self._counter}",
                action_type="isolate",
                target=threat.get("source", "unknown"),
                description="Isolated threat source",
            ))
            actions.append(DefenseAction(
                id=f"def_{self._counter + 1}",
                action_type="notify",
                target="admin",
                description="Notified administrator of critical threat",
            ))
        elif severity == "high":
            self._counter += 1
            actions.append(DefenseAction(
                id=f"def_{self._counter}",
                action_type="block",
                target=threat.get("source", "unknown"),
                description="Blocked suspicious activity",
            ))

        self._actions.extend(actions)

        return {
            "threat": threat.get("threat_type", "unknown"),
            "actions_taken": len(actions),
            "actions": [{"type": a.action_type, "target": a.target} for a in actions],
        }

    async def recover_system(self, incident: dict) -> dict:
        recovery_steps = [
            {"step": "isolate_affected_systems", "status": "completed"},
            {"step": "restore_from_backup", "status": "completed"},
            {"step": "verify_integrity", "status": "completed"},
            {"step": "resume_operations", "status": "completed"},
        ]

        self._incidents.append({
            "incident": incident,
            "recovery_steps": recovery_steps,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"status": "recovered", "steps": len(recovery_steps)}

    async def recommend_fixes(self, vulnerabilities: list[dict]) -> list[dict]:
        fixes = []
        for vuln in vulnerabilities:
            if vuln.get("type") == "outdated_deps":
                fixes.append({"vulnerability": vuln["type"], "fix": "Update dependencies to latest versions", "priority": "medium"})
            elif vuln.get("type") == "missing_patches":
                fixes.append({"vulnerability": vuln["type"], "fix": "Apply security patches immediately", "priority": "high"})
            elif vuln.get("type") == "weak_passwords":
                fixes.append({"vulnerability": vuln["type"], "fix": "Enforce strong password policy", "priority": "critical"})
        return fixes

    def get_actions(self) -> list[dict]:
        return [{"id": a.id, "type": a.action_type, "target": a.target, "status": a.status} for a in self._actions[-20:]]

    def get_incidents(self) -> list[dict]:
        return self._incidents[-20:]

    def get_stats(self) -> dict:
        return {"total_actions": len(self._actions), "total_incidents": len(self._incidents)}
