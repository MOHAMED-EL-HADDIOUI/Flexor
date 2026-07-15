"""Threat Intelligence Agent — Detect attacks, anomalies, vulnerabilities."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ThreatEvent:
    id: str
    threat_type: str
    severity: str
    description: str
    source: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ThreatIntelligenceAgent:
    def __init__(self):
        self._threats: list[ThreatEvent] = []
        self._vulnerabilities: list[dict] = []
        self._counter = 0

    async def detect_threat(self, event_data: dict) -> dict:
        threat_type = event_data.get("type", "unknown")
        severity = "low"

        if "sql_injection" in str(event_data).lower():
            severity = "critical"
            threat_type = "sql_injection"
        elif "xss" in str(event_data).lower():
            severity = "high"
            threat_type = "xss"
        elif "brute_force" in str(event_data).lower():
            severity = "medium"
            threat_type = "brute_force"

        if severity in ("critical", "high"):
            self._counter += 1
            threat = ThreatEvent(
                id=f"threat_{self._counter}",
                threat_type=threat_type,
                severity=severity,
                description=f"Detected {threat_type} attempt",
                source=event_data.get("source", "unknown"),
            )
            self._threats.append(threat)

        return {"detected": severity in ("critical", "high"), "threat_type": threat_type, "severity": severity}

    async def scan_vulnerabilities(self, system_data: dict) -> list[dict]:
        vulnerabilities = []
        if system_data.get("outdated_dependencies", 0) > 0:
            vulnerabilities.append({"type": "outdated_deps", "severity": "medium", "count": system_data["outdated_dependencies"]})
        if system_data.get("missing_patches", 0) > 0:
            vulnerabilities.append({"type": "missing_patches", "severity": "high", "count": system_data["missing_patches"]})
        if system_data.get("weak_passwords", 0) > 0:
            vulnerabilities.append({"type": "weak_passwords", "severity": "critical", "count": system_data["weak_passwords"]})

        self._vulnerabilities.extend(vulnerabilities)
        return vulnerabilities

    async def analyze_anomaly(self, behavior_data: dict) -> dict:
        anomaly_score = 0.0
        if behavior_data.get("unusual_hour", False):
            anomaly_score += 0.3
        if behavior_data.get("unusual_location", False):
            anomaly_score += 0.3
        if behavior_data.get("unusual_volume", False):
            anomaly_score += 0.2

        return {
            "anomaly_score": round(anomaly_score, 2),
            "is_anomalous": anomaly_score > 0.5,
            "risk_level": "high" if anomaly_score > 0.7 else "medium" if anomaly_score > 0.4 else "low",
        }

    def get_threats(self) -> list[dict]:
        return [{"id": t.id, "type": t.threat_type, "severity": t.severity, "source": t.source} for t in self._threats[-20:]]

    def get_vulnerabilities(self) -> list[dict]:
        return self._vulnerabilities[-20:]

    def get_stats(self) -> dict:
        return {"total_threats": len(self._threats), "total_vulnerabilities": len(self._vulnerabilities)}
