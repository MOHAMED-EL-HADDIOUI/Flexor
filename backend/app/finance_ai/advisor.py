"""Financial Intelligence Agent — Analyze budgets, investments, financial risks."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class FinancialAnalysis:
    id: str
    analysis_type: str
    result: dict
    confidence: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class FinancialIntelligenceAgent:
    def __init__(self):
        self._analyses: list[FinancialAnalysis] = []
        self._counter = 0

    async def analyze_budget(self, budget_data: dict) -> dict:
        self._counter += 1
        total_income = budget_data.get("income", 0)
        total_expenses = budget_data.get("expenses", 0)
        surplus = total_income - total_expenses

        analysis = FinancialAnalysis(
            id=f"fin_{self._counter}",
            analysis_type="budget",
            result={
                "total_income": total_income,
                "total_expenses": total_expenses,
                "surplus": surplus,
                "savings_rate": round(surplus / max(total_income, 1) * 100, 1),
            },
            confidence=0.85,
        )
        self._analyses.append(analysis)

        return {
            "surplus": surplus,
            "savings_rate": round(surplus / max(total_income, 1) * 100, 1),
            "recommendation": "Increase savings" if surplus > 0 else "Reduce expenses",
        }

    async def assess_risk(self, risk_data: dict) -> dict:
        risk_factors = risk_data.get("factors", [])
        risk_score = min(100, len(risk_factors) * 15)

        return {
            "risk_score": risk_score,
            "risk_level": "high" if risk_score > 70 else "medium" if risk_score > 40 else "low",
            "factors": risk_factors,
            "recommendation": "Diversify" if risk_score > 50 else "Maintain current strategy",
        }

    async def analyze_investment(self, investment_data: dict) -> dict:
        amount = investment_data.get("amount", 0)
        expected_return = investment_data.get("expected_return", 0.1)
        time_horizon = investment_data.get("time_horizon_years", 5)

        future_value = amount * (1 + expected_return) ** time_horizon
        total_return = future_value - amount

        return {
            "investment": amount,
            "future_value": round(future_value, 2),
            "total_return": round(total_return, 2),
            "annualized_return": round(expected_return * 100, 1),
        }

    def get_analyses(self) -> list[dict]:
        return [{"id": a.id, "type": a.analysis_type, "confidence": a.confidence} for a in self._analyses[-20:]]
