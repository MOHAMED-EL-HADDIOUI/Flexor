"""Capability Discovery Engine — Discover missing abilities, new modules, emerging opportunities."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CapabilityGap:
    id: str
    gap_type: str
    description: str
    priority: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CapabilityDiscoveryEngine:
    def __init__(self):
        self._gaps: list[CapabilityGap] = []
        self._opportunities: list[dict] = []
        self._counter = 0

    async def discover_gaps(self, current_capabilities: list[str], required_capabilities: list[str]) -> list[dict]:
        gaps = []
        for cap in required_capabilities:
            if cap not in current_capabilities:
                self._counter += 1
                gap = CapabilityGap(
                    id=f"gap_{self._counter}",
                    gap_type="missing_capability",
                    description=f"Missing capability: {cap}",
                    priority="medium",
                )
                self._gaps.append(gap)
                gaps.append({"id": gap.id, "capability": cap, "priority": gap.priority})
        return gaps

    async def discover_opportunities(self, market_data: dict) -> list[dict]:
        opportunities = []
        if market_data.get("growing_demand", 0) > 50:
            opportunities.append({"type": "market_opportunity", "description": "Growing demand detected", "potential": "high"})
        if market_data.get("technology_trend", False):
            opportunities.append({"type": "technology_opportunity", "description": "New technology trend", "potential": "medium"})
        self._opportunities.extend(opportunities)
        return opportunities

    async def suggest_new_modules(self, usage_patterns: dict) -> list[dict]:
        suggestions = []
        if usage_patterns.get("frequent_manual_work", 0) > 10:
            suggestions.append({"module": "Automation", "description": "Frequent manual work detected — suggest automation"})
        if usage_patterns.get("data_silos", 0) > 5:
            suggestions.append({"module": "Integration", "description": "Data silos detected — suggest integration"})
        return suggestions

    def get_gaps(self) -> list[dict]:
        return [{"id": g.id, "type": g.gap_type, "description": g.description, "priority": g.priority} for g in self._gaps[-20:]]

    def get_opportunities(self) -> list[dict]:
        return self._opportunities[-20:]
