"""AI Threat Defense — Detect malicious agents, misinformation, system attacks."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ThreatEvent:
    id: str
    threat_type: str
    severity: str
    source: str
    description: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AIThreatDefense:
    def __init__(self):
        self._threats: list[ThreatEvent] = []
        self._defenses: list[dict] = []
        self._counter = 0

    async def detect_threat(self, event_data: dict) -> dict:
        threat_type = "unknown"
        severity = "low"

        if event_data.get("malicious_pattern"):
            threat_type = "malicious_agent"
            severity = "critical"
        elif event_data.get("misinformation_score", 0) > 0.7:
            threat_type = "misinformation"
            severity = "high"
        elif event_data.get("attack_attempt", False):
            threat_type = "system_attack"
            severity = "critical"

        if severity in ("critical", "high"):
            self._counter += 1
            threat = ThreatEvent(
                id=f"threat_{self._counter}",
                threat_type=threat_type,
                severity=severity,
                source=event_data.get("source", "unknown"),
                description=f"Detected {threat_type}",
            )
            self._threats.append(threat)

        return {"detected": severity in ("critical", "high"), "threat_type": threat_type, "severity": severity}

    async def respond_to_threat(self, threat: dict) -> dict:
        actions = []
        if threat.get("severity") == "critical":
            actions.append({"action": "isolate", "target": threat.get("source")})
            actions.append({"action": "notify", "target": "admin"})
        elif threat.get("severity") == "high":
            actions.append({"action": "block", "target": threat.get("source")})

        self._defenses.append({"threat": threat, "actions": actions, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"actions_taken": len(actions), "actions": actions}

    def get_threats(self) -> list[dict]:
        return [{"id": t.id, "type": t.threat_type, "severity": t.severity, "source": t.source} for t in self._threats[-20:]]

    def get_stats(self) -> dict:
        return {"total_threats": len(self._threats), "total_defenses": len(self._defenses)}
