"""Governance Intelligence — Analyze governance outcomes, risks, improvements."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class GovernanceAnalysis:
    id: str
    analysis_type: str
    result: dict
    confidence: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class GovernanceIntelligence:
    def __init__(self):
        self._analyses: list[GovernanceAnalysis] = []
        self._counter = 0

    async def analyze_outcomes(self, governance_data: dict) -> dict:
        self._counter += 1
        decisions = governance_data.get("decisions", 0)
        approved = governance_data.get("approved", 0)
        approval_rate = approved / max(decisions, 1) * 100

        analysis = GovernanceAnalysis(
            id=f"gov_{self._counter}",
            analysis_type="outcomes",
            result={"decisions": decisions, "approved": approved, "approval_rate": round(approval_rate, 1)},
            confidence=0.85,
        )
        self._analyses.append(analysis)

        return {"approval_rate": round(approval_rate, 1), "health": "good" if approval_rate > 70 else "needs_review"}

    async def assess_risks(self, policies: list[dict]) -> list[dict]:
        risks = []
        for policy in policies:
            if policy.get("compliance_score", 100) < 80:
                risks.append({"policy": policy.get("name"), "risk": "compliance_gap", "severity": "high"})
            if policy.get("update_frequency", 0) > 90:
                risks.append({"policy": policy.get("name"), "risk": "outdated", "severity": "medium"})
        return risks

    async def suggest_improvements(self, governance_metrics: dict) -> list[dict]:
        suggestions = []
        if governance_metrics.get("approval_rate", 100) < 60:
            suggestions.append({"area": "policy_design", "suggestion": "Improve policy clarity and relevance"})
        if governance_metrics.get("transparency_score", 100) < 80:
            suggestions.append({"area": "transparency", "suggestion": "Increase documentation of decisions"})
        return suggestions

    def get_analyses(self) -> list[dict]:
        return [{"id": a.id, "type": a.analysis_type, "confidence": a.confidence} for a in self._analyses[-20:]]
