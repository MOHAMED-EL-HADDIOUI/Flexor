"""Feature Discovery Engine — Generate new feature ideas and optimization hypotheses."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class FeatureIdea:
    id: str
    title: str
    description: str
    impact: str  # high, medium, low
    effort: str  # high, medium, low
    priority_score: float = 0.0
    status: str = "proposed"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class FeatureDiscoveryEngine:
    def __init__(self):
        self._ideas: list[FeatureIdea] = []
        self._counter = 0

    async def generate_ideas(self, context: dict) -> list[dict]:
        ideas = []

        if context.get("low_engagement_users", 0) > 100:
            ideas.append(FeatureIdea(
                id=f"idea_{len(self._ideas) + 1}",
                title="Gamification Enhancement",
                description="Add more achievement types and social features to increase engagement",
                impact="high",
                effort="medium",
            ))

        if context.get("avg_score", 50) > 70:
            ideas.append(FeatureIdea(
                id=f"idea_{len(self._ideas) + 2}",
                title="Advanced Challenges",
                description="Create expert-level challenges for high-performing users",
                impact="medium",
                effort="low",
            ))

        if context.get("coach_engagement", 50) < 40:
            ideas.append(FeatureIdea(
                id=f"idea_{len(self._ideas) + 3}",
                title="Interactive Coach",
                description="Add voice and visual elements to coaching interactions",
                impact="high",
                effort="high",
            ))

        self._ideas.extend(ideas)
        return [{"id": i.id, "title": i.title, "impact": i.impact, "effort": i.effort} for i in ideas]

    async def prioritize(self) -> list[dict]:
        for idea in self._ideas:
            impact_score = {"high": 3, "medium": 2, "low": 1}.get(idea.impact, 1)
            effort_score = {"high": 1, "medium": 2, "low": 3}.get(idea.effort, 1)
            idea.priority_score = impact_score * effort_score

        sorted_ideas = sorted(self._ideas, key=lambda i: i.priority_score, reverse=True)
        return [{"id": i.id, "title": i.title, "priority_score": i.priority_score, "status": i.status} for i in sorted_ideas]

    def get_ideas(self) -> list[dict]:
        return [{"id": i.id, "title": i.title, "impact": i.impact, "effort": i.effort, "status": i.status} for i in self._ideas]
