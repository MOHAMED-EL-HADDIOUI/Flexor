"""Civilization Health Score — Evaluate stability, resilience, evolution speed."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class HealthComponent:
    name: str
    score: float
    weight: float


class CivilizationHealthScore:
    def __init__(self):
        self._components: list[HealthComponent] = []

    def add_component(self, name: str, score: float, weight: float = 1.0):
        self._components.append(HealthComponent(name=name, score=score, weight=weight))

    async def calculate_health(self) -> dict:
        if not self._components:
            return {"overall_health": 0, "components": {}, "status": "no_data"}

        total_weight = sum(c.weight for c in self._components)
        overall = sum(c.score * c.weight for c in self._components) / max(total_weight, 1)

        components = {c.name: round(c.score, 2) for c in self._components}

        return {
            "overall_health": round(overall, 2),
            "components": components,
            "status": "healthy" if overall > 70 else "warning" if overall > 40 else "critical",
            "recommendations": self._generate_recommendations(components),
        }

    def _generate_recommendations(self, components: dict) -> list[str]:
        recs = []
        for name, score in components.items():
            if score < 40:
                recs.append(f"Improve {name.replace('_', ' ')} (currently {score:.0f})")
        return recs

    async def get_stability(self) -> dict:
        if not self._components:
            return {"stability": 0}
        avg_score = sum(c.score for c in self._components) / len(self._components)
        return {"stability": round(avg_score, 2), "components": len(self._components)}

    async def get_resilience(self) -> dict:
        if not self._components:
            return {"resilience": 0}
        min_score = min(c.score for c in self._components)
        return {"resilience": round(min_score, 2), "weakest_component": min(self._components, key=lambda c: c.score).name}
