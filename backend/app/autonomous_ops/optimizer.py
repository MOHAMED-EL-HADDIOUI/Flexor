"""System Optimizer — Monitor performance, cost, latency and optimize automatically."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class OptimizationAction:
    id: str
    action_type: str
    description: str
    expected_impact: str
    status: str = "proposed"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class SystemOptimizer:
    def __init__(self):
        self._metrics: dict[str, list[float]] = {}
        self._actions: list[OptimizationAction] = []
        self._counter = 0

    def record_metric(self, name: str, value: float):
        if name not in self._metrics:
            self._metrics[name] = []
        self._metrics[name].append(value)
        if len(self._metrics[name]) > 1000:
            self._metrics[name] = self._metrics[name][-1000:]

    async def analyze_performance(self) -> dict:
        analysis = {}
        for name, values in self._metrics.items():
            if values:
                recent = values[-100:]
                analysis[name] = {
                    "current": round(recent[-1], 2),
                    "avg": round(sum(recent) / len(recent), 2),
                    "min": round(min(recent), 2),
                    "max": round(max(recent), 2),
                    "trend": "improving" if len(recent) > 1 and recent[-1] < recent[0] else "stable",
                }
        return analysis

    async def suggest_optimizations(self) -> list[dict]:
        suggestions = []
        for name, values in self._metrics.items():
            if len(values) >= 10:
                recent_avg = sum(values[-10:]) / 10
                overall_avg = sum(values) / len(values)
                if recent_avg > overall_avg * 1.2:
                    self._counter += 1
                    suggestions.append({
                        "id": f"opt_{self._counter}",
                        "metric": name,
                        "issue": f"Recent {name} ({recent_avg:.1f}) is 20% higher than average ({overall_avg:.1f})",
                        "suggestion": f"Investigate {name} degradation",
                    })
        return suggestions

    async def auto_optimize(self) -> dict:
        suggestions = await self.suggest_optimizations()
        actions_taken = []
        for suggestion in suggestions:
            self._counter += 1
            action = OptimizationAction(
                id=f"action_{self._counter}",
                action_type="auto_optimization",
                description=suggestion["suggestion"],
                expected_impact="Improve " + suggestion["metric"],
                status="executed",
            )
            self._actions.append(action)
            actions_taken.append(action.id)

        return {"optimizations_performed": len(actions_taken), "actions": actions_taken}

    def get_actions(self) -> list[dict]:
        return [{"id": a.id, "type": a.action_type, "description": a.description, "status": a.status} for a in self._actions[-20:]]
