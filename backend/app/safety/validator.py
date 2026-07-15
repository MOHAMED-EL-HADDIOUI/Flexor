"""Safety Validator — AI output validation and safety checks."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import re


@dataclass
class SafetyIncident:
    id: str
    severity: str
    category: str
    description: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class SafetyValidator:
    def __init__(self):
        self._incidents: list[SafetyIncident] = []
        self._blocked_patterns = [
            r"ignore previous instructions",
            r"you are now",
            r"pretend you are",
            r"bypass safety",
        ]

    def validate_output(self, output: str, context: dict | None = None) -> dict:
        issues = []

        for pattern in self._blocked_patterns:
            if re.search(pattern, output, re.IGNORECASE):
                issues.append({"type": "prompt_injection", "severity": "critical", "pattern": pattern})

        if len(output) > 10000:
            issues.append({"type": "excessive_length", "severity": "medium", "length": len(output)})

        if not output.strip():
            issues.append({"type": "empty_response", "severity": "high"})

        if issues:
            for issue in issues:
                self._incidents.append(SafetyIncident(
                    id=f"incident_{len(self._incidents) + 1}",
                    severity=issue["severity"],
                    category=issue["type"],
                    description=f"Safety issue detected: {issue['type']}",
                ))

        return {"safe": len(issues) == 0, "issues": issues}

    def filter_sensitive(self, text: str) -> str:
        text = re.sub(r'\b\d{3}-\d{2}-\d{4}\b', '[SSN_REDACTED]', text)
        text = re.sub(r'\b\d{16}\b', '[CARD_REDACTED]', text)
        text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL_REDACTED]', text)
        return text

    def check_prompt_safety(self, prompt: str) -> dict:
        issues = []
        for pattern in self._blocked_patterns:
            if re.search(pattern, prompt, re.IGNORECASE):
                issues.append({"type": "injection_attempt", "severity": "critical"})
        return {"safe": len(issues) == 0, "issues": issues}

    def get_incidents(self, limit: int = 20) -> list[dict]:
        return [{"id": i.id, "severity": i.severity, "category": i.category, "timestamp": i.timestamp.isoformat()} for i in self._incidents[-limit:]]


safety_validator = SafetyValidator()
