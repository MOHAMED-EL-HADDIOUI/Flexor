"""Executive AI Advisor — Analyze strategy, risks, opportunities, market signals."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class BusinessInsight:
    id: str
    insight_type: str  # strategy, risk, opportunity, market_signal
    description: str
    impact: str  # high, medium, low
    confidence: float
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ExecutiveAIAdvisor:
    def __init__(self):
        self._insights: list[BusinessInsight] = []
        self._counter = 0

    async def analyze_strategy(self, strategy_data: dict) -> dict:
        self._counter += 1
        insight = BusinessInsight(
            id=f"insight_{self._counter}",
            insight_type="strategy",
            description=f"Strategy analysis: {strategy_data.get('name', 'unknown')}",
            impact="high",
            confidence=0.8,
        )
        self._insights.append(insight)

        return {
            "strategy": strategy_data.get("name"),
            "strengths": strategy_data.get("strengths", []),
            "weaknesses": strategy_data.get("weaknesses", []),
            "recommendations": ["Focus on core competencies", "Diversify revenue streams"],
        }

    async def identify_risks(self, context: dict) -> list[dict]:
        risks = []
        if context.get("market_volatility", 0) > 0.7:
            risks.append({"type": "market_volatility", "severity": "high", "description": "High market volatility detected"})
        if context.get("competition_increase", False):
            risks.append({"type": "competition", "severity": "medium", "description": "Increasing competition"})
        return risks

    async def identify_opportunities(self, context: dict) -> list[dict]:
        opportunities = []
        if context.get("growing_market", False):
            opportunities.append({"type": "market_growth", "potential": "high", "description": "Growing market opportunity"})
        if context.get("technology_trend", False):
            opportunities.append({"type": "technology", "potential": "medium", "description": "New technology trend"})
        return opportunities

    def get_insights(self) -> list[dict]:
        return [{"id": i.id, "type": i.insight_type, "description": i.description, "impact": i.impact} for i in self._insights[-20:]]
