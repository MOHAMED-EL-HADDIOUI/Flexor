"""AI Constitution — Define agent rights, limitations, human authority."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ConstitutionalRight:
    right_type: str
    description: str
    scope: str  # all_agents, specific_agents, human_only
    limitations: list[str] = field(default_factory=list)


class AIConstitution:
    def __init__(self):
        self._rights: list[ConstitutionalRight] = [
            ConstitutionalRight(right_type="right_to_explanation", description="All AI decisions must be explainable", scope="all_agents"),
            ConstitutionalRight(right_type="right_to_privacy", description="User data must be protected", scope="all_agents", limitations=["Must comply with data protection laws"]),
            ConstitutionalRight(right_type="right_to_safety", description="AI must not cause harm", scope="all_agents"),
            ConstitutionalRight(right_type="human_authority", description="Humans have final authority over AI", scope="human_only"),
            ConstitutionalRight(right_type="right_to_transparency", description="AI must disclose when it is being used", scope="all_agents"),
        ]
        self._amendments: list[dict] = []

    def get_rights(self) -> list[dict]:
        return [{"type": r.right_type, "description": r.description, "scope": r.scope, "limitations": r.limitations} for r in self._rights]

    def add_amendment(self, amendment: dict):
        self._amendments.append({**amendment, "added_at": datetime.now(timezone.utc).isoformat()})

    def check_violation(self, action: dict) -> list[dict]:
        violations = []
        if action.get("type") == "decision" and not action.get("explanation"):
            violations.append({"right": "right_to_explanation", "description": "Decision lacks explanation"})
        if action.get("data_access") and not action.get("consent"):
            violations.append({"right": "right_to_privacy", "description": "Data access without consent"})
        return violations

    def get_amendments(self) -> list[dict]:
        return self._amendments
