"""Architecture Optimizer — Analyze code quality, bottlenecks, improvements."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class OptimizationSuggestion:
    id: str
    category: str
    description: str
    priority: str
    expected_impact: str


class ArchitectureOptimizer:
    def __init__(self):
        self._suggestions: list[OptimizationSuggestion] = []
        self._metrics: dict[str, list[float]] = {}
        self._counter = 0

    def record_metric(self, name: str, value: float):
        if name not in self._metrics:
            self._metrics[name] = []
        self._metrics[name].append(value)
        if len(self._metrics[name]) > 1000:
            self._metrics[name] = self._metrics[name][-1000:]

    async def analyze_code_quality(self, codebase_stats: dict) -> dict:
        issues = []
        if codebase_stats.get("complexity", 0) > 10:
            issues.append({"type": "high_complexity", "severity": "medium"})
        if codebase_stats.get("duplication", 0) > 0.2:
            issues.append({"type": "code_duplication", "severity": "low"})
        return {"issues": issues, "score": max(0, 100 - len(issues) * 10)}

    async def detect_bottlenecks(self) -> list[dict]:
        bottlenecks = []
        for name, values in self._metrics.items():
            if len(values) >= 10:
                recent = values[-10:]
                avg = sum(recent) / len(recent)
                if name == "latency" and avg > 1000:
                    bottlenecks.append({"metric": name, "avg": round(avg, 1), "issue": "High latency"})
                elif name == "error_rate" and avg > 0.05:
                    bottlenecks.append({"metric": name, "avg": round(avg, 3), "issue": "High error rate"})
        return bottlenecks

    async def suggest_improvements(self) -> list[dict]:
        suggestions = []
        bottlenecks = await self.detect_bottlenecks()
        for b in bottlenecks:
            self._counter += 1
            suggestions.append(OptimizationSuggestion(
                id=f"sug_{self._counter}",
                category="performance",
                description=f"Optimize {b['metric']}: {b['issue']}",
                priority="high" if "latency" in b["metric"] else "medium",
                expected_impact="Improve response time",
            ))
        return [{"id": s.id, "category": s.category, "description": s.description, "priority": s.priority} for s in suggestions]
