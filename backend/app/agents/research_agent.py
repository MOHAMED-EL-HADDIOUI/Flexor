"""Research Agent — Analyzes experiments, finds patterns, generates insights."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Insight:
    id: str
    type: str
    description: str
    evidence: list[str]
    confidence: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ResearchAgent:
    def __init__(self):
        self.agent_id = "research"
        self.insights: list[Insight] = []
        self.patterns: list[dict] = []
        self.metrics = {"insights_generated": 0, "patterns_found": 0}

    async def analyze_experiments(self, experiments: list[dict]) -> list[dict]:
        findings = []
        for exp in experiments:
            if exp.get("status") == "completed":
                finding = {
                    "experiment": exp.get("name"),
                    "winner": exp.get("winner", "none"),
                    "lift": exp.get("lift", 0),
                    "significance": exp.get("significant", False),
                }
                findings.append(finding)

                if finding["significance"] and finding["lift"] > 5:
                    insight = Insight(
                        id=f"insight_{len(self.insights) + 1}",
                        type="experiment_result",
                        description=f"Experiment '{finding['experiment']}' showed {finding['lift']:.1f}% improvement",
                        evidence=[f"Lift: {finding['lift']:.1f}%", f"Winner: {finding['winner']}"],
                        confidence=0.8,
                    )
                    self.insights.append(insight)
                    self.metrics["insights_generated"] += 1

        return findings

    async def find_patterns(self, data: list[dict]) -> list[dict]:
        patterns = []
        if len(data) >= 10:
            scores = [d.get("score", 50) for d in data]
            avg = sum(scores) / len(scores)
            if avg > 70:
                patterns.append({"type": "high_performance", "description": "Consistently high scores detected", "strength": "strong"})
                self.metrics["patterns_found"] += 1

        self.patterns.extend(patterns)
        return patterns

    async def generate_insights(self, context: dict) -> list[dict]:
        new_insights = []

        if context.get("improvement_rate", 0) > 5:
            new_insights.append({"type": "improvement", "description": "Rapid improvement detected", "confidence": 0.7})

        if context.get("consistency", 0) > 80:
            new_insights.append({"type": "consistency", "description": "High consistency in practice", "confidence": 0.8})

        for insight_data in new_insights:
            insight = Insight(
                id=f"insight_{len(self.insights) + 1}",
                type=insight_data["type"],
                description=insight_data["description"],
                evidence=[],
                confidence=insight_data["confidence"],
            )
            self.insights.append(insight)
            self.metrics["insights_generated"] += 1

        return new_insights

    def get_insights(self) -> list[dict]:
        return [{"id": i.id, "type": i.type, "description": i.description, "confidence": i.confidence} for i in self.insights[-20:]]

    def get_metrics(self) -> dict:
        return self.metrics
