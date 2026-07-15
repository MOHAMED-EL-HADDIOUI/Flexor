"""Quality Agent — Monitors AI outputs, detects regressions, suggests improvements."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class QualityIssue:
    id: str
    severity: str
    category: str
    description: str
    suggestion: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class QualityAgent:
    def __init__(self):
        self.agent_id = "quality"
        self.issues: list[QualityIssue] = []
        self.metrics = {"issues_detected": 0, "regressions_found": 0}

    async def monitor_output(self, output: dict, expected: dict | None = None) -> dict:
        issues = []

        if not output.get("success", True):
            issues.append(QualityIssue(
                id=f"issue_{len(self.issues) + 1}",
                severity="high",
                category="failure",
                description=f"AI output failed: {output.get('error', 'unknown')}",
                suggestion="Check provider availability and retry",
            ))

        if output.get("latency_ms", 0) > 10000:
            issues.append(QualityIssue(
                id=f"issue_{len(self.issues) + 1}",
                severity="medium",
                category="performance",
                description=f"High latency: {output.get('latency_ms', 0)}ms",
                suggestion="Consider caching or provider optimization",
            ))

        self.issues.extend(issues)
        self.metrics["issues_detected"] += len(issues)
        return {"issues": len(issues), "details": [{"severity": i.severity, "category": i.category} for i in issues]}

    async def detect_regressions(self, current_metrics: dict, baseline_metrics: dict) -> list[dict]:
        regressions = []
        for metric, current in current_metrics.items():
            baseline = baseline_metrics.get(metric)
            if baseline and isinstance(current, (int, float)) and isinstance(baseline, (int, float)):
                change = (current - baseline) / max(baseline, 1) * 100
                if change < -10:
                    regressions.append({
                        "metric": metric,
                        "baseline": baseline,
                        "current": current,
                        "change": round(change, 1),
                        "severity": "high" if change < -20 else "medium",
                    })
                    self.metrics["regressions_found"] += 1
        return regressions

    async def suggest_improvements(self, issues: list[dict]) -> list[dict]:
        suggestions = []
        for issue in issues:
            if issue.get("category") == "failure":
                suggestions.append({"priority": "high", "suggestion": "Add retry logic and fallback providers"})
            elif issue.get("category") == "performance":
                suggestions.append({"priority": "medium", "suggestion": "Implement response caching"})
        return suggestions

    def get_issues(self) -> list[dict]:
        return [{"id": i.id, "severity": i.severity, "category": i.category, "description": i.description} for i in self.issues[-20:]]

    def get_metrics(self) -> dict:
        return self.metrics
