"""Cost Center — Token accounting, provider comparison, budget alerts, optimization."""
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
    department: str = "default"
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CostCenter:
    def __init__(self):
        self._records: list[CostRecord] = []
        self._budgets: dict[str, float] = {}
        self._alerts: list[dict] = []

    def record_cost(self, provider: str, model: str, tokens_in: int, tokens_out: int, cost_usd: float, department: str = "default"):
        self._records.append(CostRecord(provider=provider, model=model, tokens_in=tokens_in, tokens_out=tokens_out, cost_usd=cost_usd, department=department))

    def set_budget(self, department: str, budget_usd: float):
        self._budgets[department] = budget_usd

    def get_cost_summary(self, department: str | None = None, days: int = 30) -> dict:
        cutoff = datetime.now(timezone.utc).timestamp() - days * 86400
        records = [r for r in self._records if r.timestamp.timestamp() > cutoff]
        if department:
            records = [r for r in records if r.department == department]

        total_cost = sum(r.cost_usd for r in records)
        total_tokens = sum(r.tokens_in + r.tokens_out for r in records)

        by_provider = {}
        for r in records:
            if r.provider not in by_provider:
                by_provider[r.provider] = {"cost": 0, "tokens": 0}
            by_provider[r.provider]["cost"] += r.cost_usd
            by_provider[r.provider]["tokens"] += r.tokens_in + r.tokens_out

        return {
            "total_cost_usd": round(total_cost, 4),
            "total_tokens": total_tokens,
            "avg_cost_per_1k": round(total_cost / max(total_tokens, 1) * 1000, 4),
            "by_provider": {k: {"cost": round(v["cost"], 4), "tokens": v["tokens"]} for k, v in by_provider.items()},
        }

    def check_budget(self, department: str) -> dict:
        budget = self._budgets.get(department, float("inf"))
        summary = self.get_cost_summary(department=department, days=30)
        spent = summary["total_cost_usd"]
        return {"budget": budget, "spent": round(spent, 4), "remaining": round(budget - spent, 4), "utilization": round(spent / max(budget, 1) * 100, 1)}

    def get_recommendations(self) -> list[dict]:
        recs = []
        summary = self.get_cost_summary()
        for provider, data in summary.get("by_provider", {}).items():
            if data["cost"] > 10:
                recs.append({"provider": provider, "recommendation": f"High cost (${data['cost']:.2f}) — consider optimization", "priority": "high"})
        return recs


cost_center = CostCenter()
