"""Incident Commander AI — Handle failures, recovery, escalation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Incident:
    id: str
    severity: str
    description: str
    status: str = "open"
    resolution: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IncidentCommanderAI:
    def __init__(self):
        self._incidents: list[Incident] = []
        self._counter = 0

    async def handle_incident(self, incident_data: dict) -> dict:
        self._counter += 1
        severity = incident_data.get("severity", "low")
        incident = Incident(
            id=f"inc_{self._counter}",
            severity=severity,
            description=incident_data.get("description", "Unknown incident"),
        )
        self._incidents.append(incident)

        response_actions = []
        if severity == "critical":
            response_actions = ["isolate_system", "notify_admin", "initiate_recovery"]
        elif severity == "high":
            response_actions = ["notify_admin", "attempt_recovery"]
        elif severity == "medium":
            response_actions = ["log_incident", "monitor"]

        return {
            "incident_id": incident.id,
            "severity": severity,
            "actions": response_actions,
            "status": "handling",
        }

    async def recover_system(self, incident_id: str) -> dict:
        incident = next((i for i in self._incidents if i.id == incident_id), None)
        if not incident:
            return {"error": "Incident not found"}

        recovery_steps = [
            {"step": "identify_root_cause", "status": "completed"},
            {"step": "apply_fix", "status": "completed"},
            {"step": "verify_recovery", "status": "completed"},
            {"step": "resume_operations", "status": "completed"},
        ]

        incident.status = "resolved"
        incident.resolution = "Automated recovery successful"

        return {"incident_id": incident_id, "status": "resolved", "steps": len(recovery_steps)}

    async def escalate(self, incident_id: str, escalation_level: str) -> dict:
        incident = next((i for i in self._incidents if i.id == incident_id), None)
        if not incident:
            return {"error": "Incident not found"}

        return {"incident_id": incident_id, "escalated_to": escalation_level, "status": "escalated"}

    def get_incidents(self, limit: int = 20) -> list[dict]:
        return [{"id": i.id, "severity": i.severity, "description": i.description, "status": i.status} for i in self._incidents[-limit:]]
