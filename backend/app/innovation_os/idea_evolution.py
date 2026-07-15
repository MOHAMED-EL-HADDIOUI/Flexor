"""Idea Evolution Engine — Manage ideas, prototypes, experiments, inventions."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Idea:
    id: str
    title: str
    description: str
    stage: str  # idea, prototype, experiment, invention
    impact_score: float = 0.0
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IdeaEvolutionEngine:
    def __init__(self):
        self._ideas: list[Idea] = []
        self._counter = 0

    def create_idea(self, title: str, description: str) -> Idea:
        self._counter += 1
        idea = Idea(id=f"idea_{self._counter}", title=title, description=description, stage="idea")
        self._ideas.append(idea)
        return idea

    async def evolve_idea(self, idea_id: str, new_stage: str) -> dict:
        idea = next((i for i in self._ideas if i.id == idea_id), None)
        if not idea:
            return {"error": "Idea not found"}

        valid_transitions = {"idea": "prototype", "prototype": "experiment", "experiment": "invention"}
        if valid_transitions.get(idea.stage) == new_stage:
            idea.stage = new_stage
            return {"idea_id": idea_id, "stage": new_stage, "status": "evolved"}
        else:
            return {"error": f"Invalid transition from {idea.stage} to {new_stage}"}

    async def evaluate_impact(self, idea_id: str, impact_metrics: dict) -> dict:
        idea = next((i for i in self._ideas if i.id == idea_id), None)
        if not idea:
            return {"error": "Idea not found"}

        idea.impact_score = impact_metrics.get("impact", 0)
        return {"idea_id": idea_id, "impact_score": idea.impact_score}

    def get_ideas(self, stage: str | None = None) -> list[dict]:
        ideas = self._ideas
        if stage:
            ideas = [i for i in ideas if i.stage == stage]
        return [{"id": i.id, "title": i.title, "stage": i.stage, "impact": i.impact_score} for i in ideas]
