"""Intelligence Value Engine — Measure AI contribution value, knowledge impact, innovation value."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ValueContribution:
    id: str
    contributor: str
    contribution_type: str
    value: float
    impact: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceValueEngine:
    def __init__(self):
        self._contributions: list[ValueContribution] = []
        self._total_value: dict[str, float] = {}
        self._counter = 0

    def record_contribution(self, contributor: str, contribution_type: str, value: float) -> ValueContribution:
        self._counter += 1
        contribution = ValueContribution(
            id=f"vc_{self._counter}",
            contributor=contributor,
            contribution_type=contribution_type,
            value=value,
            impact="high" if value > 100 else "medium" if value > 50 else "low",
        )
        self._contributions.append(contribution)
        self._total_value[contributor] = self._total_value.get(contributor, 0) + value
        return contribution

    def get_value_summary(self, contributor: str | None = None) -> dict:
        if contributor:
            return {
                "contributor": contributor,
                "total_value": round(self._total_value.get(contributor, 0), 2),
                "contributions": len([c for c in self._contributions if c.contributor == contributor]),
            }

        return {
            "total_contributors": len(self._total_value),
            "total_value": round(sum(self._total_value.values()), 2),
            "total_contributions": len(self._contributions),
        }

    def get_top_contributors(self, limit: int = 10) -> list[dict]:
        sorted_contributors = sorted(self._total_value.items(), key=lambda x: x[1], reverse=True)
        return [{"contributor": c, "value": round(v, 2)} for c, v in sorted_contributors[:limit]]

    def get_contributions(self, limit: int = 20) -> list[dict]:
        return [{"id": c.id, "contributor": c.contributor, "type": c.contribution_type, "value": c.value, "impact": c.impact} for c in self._contributions[-limit:]]
