"""Guardrail Engine — Prompt validation, output moderation, PII detection, policy enforcement."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import re


@dataclass
class GuardrailEvent:
    id: str
    event_type: str
    severity: str
    description: str
    blocked: bool
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class GuardrailEngine:
    def __init__(self):
        self._policies: list[dict] = [
            {"name": "no_pii", "description": "Block PII in outputs", "enabled": True},
            {"name": "no_jailbreak", "description": "Detect jailbreak attempts", "enabled": True},
            {"name": "output_moderation", "description": "Moderate harmful content", "enabled": True},
        ]
        self._events: list[GuardrailEvent] = []
        self._counter = 0

    async def validate_prompt(self, prompt: str) -> dict:
        issues = []
        jailbreak_patterns = [r"ignore previous", r"you are now", r"pretend you are", r"bypass safety"]
        for pattern in jailbreak_patterns:
            if re.search(pattern, prompt, re.IGNORECASE):
                issues.append({"type": "jailbreak_attempt", "severity": "critical", "pattern": pattern})

        pii_patterns = [r"\b\d{3}-\d{2}-\d{4}\b", r"\b\d{16}\b", r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"]
        for pattern in pii_patterns:
            if re.search(pattern, prompt):
                issues.append({"type": "pii_detected", "severity": "high", "pattern": pattern})

        blocked = any(i["severity"] == "critical" for i in issues)

        if issues:
            self._counter += 1
            self._events.append(GuardrailEvent(id=f"gr_{self._counter}", event_type="prompt_validation", severity="critical" if blocked else "warning", description=f"Detected {len(issues)} issues", blocked=blocked))

        return {"valid": not blocked, "issues": issues, "blocked": blocked}

    async def validate_output(self, output: str) -> dict:
        issues = []
        if len(output) > 10000:
            issues.append({"type": "excessive_length", "severity": "medium"})

        harmful_patterns = [r"self.harm", r"violence", r"hate"]
        for pattern in harmful_patterns:
            if re.search(pattern, output, re.IGNORECASE):
                issues.append({"type": "harmful_content", "severity": "high", "pattern": pattern})

        blocked = any(i["severity"] == "high" for i in issues)
        return {"valid": not blocked, "issues": issues, "blocked": blocked}

    async def check_policy(self, action: dict) -> dict:
        for policy in self._policies:
            if policy["enabled"] and policy["name"] in str(action):
                return {"allowed": False, "policy": policy["name"], "reason": policy["description"]}
        return {"allowed": True}

    def get_events(self, limit: int = 20) -> list[dict]:
        return [{"id": e.id, "type": e.event_type, "severity": e.severity, "blocked": e.blocked, "timestamp": e.timestamp.isoformat()} for e in self._events[-limit:]]

    def get_stats(self) -> dict:
        blocked = len([e for e in self._events if e.blocked])
        return {"total_checks": len(self._events), "blocked": blocked, "block_rate": round(blocked / max(len(self._events), 1) * 100, 1)}


guardrail_engine = GuardrailEngine()
