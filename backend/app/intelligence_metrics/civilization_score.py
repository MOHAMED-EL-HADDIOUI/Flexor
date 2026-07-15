"""Civilization Score Engine — Measure intelligence growth, innovation, collaboration, economic value."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CivilizationScore:
    intelligence_growth: float = 0.0
    innovation_score: float = 0.0
    collaboration_score: float = 0.0
    economic_value: float = 0.0
    overall: float = 0.0


class CivilizationScoreEngine:
    def __init__(self):
        self._scores: list[CivilizationScore] = []

    async def calculate_score(self, metrics: dict) -> dict:
        intelligence = metrics.get("intelligence_growth", 50)
        innovation = metrics.get("innovation_score", 50)
        collaboration = metrics.get("collaboration_score", 50)
        economic = metrics.get("economic_value", 50)

        overall = (intelligence * 0.3 + innovation * 0.25 + collaboration * 0.25 + economic * 0.2)

        score = CivilizationScore(
            intelligence_growth=intelligence,
            innovation_score=innovation,
            collaboration_score=collaboration,
            economic_value=economic,
            overall=overall,
        )
        self._scores.append(score)

        return {
            "intelligence_growth": round(intelligence, 1),
            "innovation_score": round(innovation, 1),
            "collaboration_score": round(collaboration, 1),
            "economic_value": round(economic, 1),
            "overall_score": round(overall, 1),
            "grade": "A" if overall > 80 else "B" if overall > 60 else "C" if overall > 40 else "D",
        }

    async def get_trend(self, days: int = 30) -> dict:
        if len(self._scores) < 2:
            return {"trend": "insufficient_data"}

        recent = self._scores[-5:]
        older = self._scores[-10:-5] if len(self._scores) >= 10 else self._scores[:5]

        recent_avg = sum(s.overall for s in recent) / len(recent)
        older_avg = sum(s.overall for s in older) / len(older)

        return {
            "recent_avg": round(recent_avg, 1),
            "older_avg": round(older_avg, 1),
            "change": round(recent_avg - older_avg, 1),
            "trend": "improving" if recent_avg > older_avg + 2 else "declining" if recent_avg < older_avg - 2 else "stable",
        }

    def get_history(self, limit: int = 20) -> list[dict]:
        return [{"overall": round(s.overall, 1), "intelligence": round(s.intelligence_growth, 1), "innovation": round(s.innovation_score, 1)} for s in self._scores[-limit:]]
