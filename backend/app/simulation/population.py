"""Population Simulator — Analyze groups, organizations, learning trends."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class PopulationGroup:
    id: str
    name: str
    size: int
    avg_score: float
    growth_rate: float


class PopulationSimulator:
    def __init__(self):
        self._groups: dict[str, PopulationGroup] = {}

    def add_group(self, group_id: str, name: str, users: list[dict]) -> PopulationGroup:
        scores = [u.get("score", 50) for u in users]
        avg_score = sum(scores) / len(scores) if scores else 50
        group = PopulationGroup(id=group_id, name=name, size=len(users), avg_score=round(avg_score, 1), growth_rate=0.0)
        self._groups[group_id] = group
        return group

    async def analyze_population(self, group_id: str) -> dict:
        group = self._groups.get(group_id)
        if not group:
            return {"error": "Group not found"}

        return {
            "group_id": group_id,
            "name": group.name,
            "size": group.size,
            "avg_score": group.avg_score,
            "growth_rate": group.growth_rate,
            "health": "healthy" if group.avg_score > 60 else "needs_attention",
        }

    async def compare_groups(self, group_ids: list[str]) -> dict:
        groups = [self._groups[gid] for gid in group_ids if gid in self._groups]
        if not groups:
            return {"error": "No groups found"}

        avg_scores = {g.name: g.avg_score for g in groups}
        best = max(groups, key=lambda g: g.avg_score)

        return {
            "groups": avg_scores,
            "best_performing": best.name,
            "score_range": {"min": min(g.avg_score for g in groups), "max": max(g.avg_score for g in groups)},
        }

    async def predict_trend(self, group_id: str, days: int = 30) -> dict:
        group = self._groups.get(group_id)
        if not group:
            return {"error": "Group not found"}

        predicted_score = min(100, group.avg_score + group.growth_rate * days)
        return {
            "current_score": group.avg_score,
            "predicted_score": round(predicted_score, 1),
            "days": days,
            "growth_rate": group.growth_rate,
        }

    def list_groups(self) -> list[dict]:
        return [{"id": g.id, "name": g.name, "size": g.size, "avg_score": g.avg_score} for g in self._groups.values()]
