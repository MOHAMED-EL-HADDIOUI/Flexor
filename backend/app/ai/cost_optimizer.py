"""Cost Optimizer — AI cost tracking and optimization."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CostRecord:
    provider: str
    model: str
    tokens_in: int
    tokens_out: int
    cost_usd: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CostOptimizer:
    def __init__(self):
        self._records: list[CostRecord] = []
        self._budgets: dict[str, float] = {}

    def record_cost(self, provider: str, model: str, tokens_in: int, tokens_out: int, cost_usd: float):
        self._records.append(CostRecord(provider=provider, model=model, tokens_in=tokens_in, tokens_out=tokens_out, cost_usd=cost_usd))

    def set_budget(self, provider: str, budget_usd: float):
        self._budgets[provider] = budget_usd

    def get_cost_summary(self, provider: str | None = None, days: int = 30) -> dict:
        cutoff = datetime.now(timezone.utc).timestamp() - days * 86400
        records = [r for r in self._records if r.timestamp.timestamp() > cutoff]
        if provider:
            records = [r for r in records if r.provider == provider]

        total_cost = sum(r.cost_usd for r in records)
        total_tokens_in = sum(r.tokens_in for r in records)
        total_tokens_out = sum(r.tokens_out for r in records)

        by_provider = {}
        for r in records:
            if r.provider not in by_provider:
                by_provider[r.provider] = {"cost": 0, "tokens_in": 0, "tokens_out": 0}
            by_provider[r.provider]["cost"] += r.cost_usd
            by_provider[r.provider]["tokens_in"] += r.tokens_in
            by_provider[r.provider]["tokens_out"] += r.tokens_out

        return {
            "total_cost_usd": round(total_cost, 4),
            "total_tokens_in": total_tokens_in,
            "total_tokens_out": total_tokens_out,
            "avg_cost_per_1k": round(total_cost / max(total_tokens_in + total_tokens_out, 1) * 1000, 4),
            "by_provider": {k: {"cost": round(v["cost"], 4), "tokens": v["tokens_in"] + v["tokens_out"]} for k, v in by_provider.items()},
        }

    def check_budget(self, provider: str) -> dict:
        budget = self._budgets.get(provider, float("inf"))
        summary = self.get_cost_summary(provider=provider, days=30)
        spent = summary["total_cost_usd"]
        remaining = budget - spent
        return {"budget": budget, "spent": round(spent, 4), "remaining": round(remaining, 4), "utilization": round(spent / max(budget, 1) * 100, 1)}

    def suggest_optimization(self) -> list[dict]:
        suggestions = []
        summary = self.get_cost_summary()
        for provider, data in summary.get("by_provider", {}).items():
            if data["cost"] > 10:
                suggestions.append({"provider": provider, "suggestion": f"High cost (${data['cost']:.2f}) — consider using a cheaper model", "priority": "high"})
        return suggestions


cost_optimizer = CostOptimizer()
