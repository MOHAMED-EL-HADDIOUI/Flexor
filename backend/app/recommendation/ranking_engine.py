"""Ranking Engine — Multi-objective optimization for recommendations."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Recommendation:
    item_id: str
    item_type: str
    score: float
    confidence: float
    expected_benefit: float
    reasoning: str
    supporting_data: dict = field(default_factory=dict)


class RankingEngine:
    def __init__(self):
        self._weights = {
            "relevance": 0.4,
            "difficulty_fit": 0.2,
            "novelty": 0.15,
            "expected_improvement": 0.15,
            "engagement": 0.1,
        }

    def rank(self, candidates: list[dict], user_context: dict) -> list[Recommendation]:
        scored = []
        for candidate in candidates:
            score = self._calculate_score(candidate, user_context)
            confidence = self._calculate_confidence(candidate, user_context)
            benefit = self._estimate_benefit(candidate, user_context)
            reasoning = self._generate_reasoning(candidate, user_context)

            scored.append(Recommendation(
                item_id=candidate["id"],
                item_type=candidate.get("type", "challenge"),
                score=round(score, 4),
                confidence=round(confidence, 2),
                expected_benefit=round(benefit, 1),
                reasoning=reasoning,
                supporting_data={"candidate": candidate},
            ))

        return sorted(scored, key=lambda r: r.score, reverse=True)

    def _calculate_score(self, candidate: dict, context: dict) -> float:
        relevance = self._calculate_relevance(candidate, context)
        difficulty_fit = self._calculate_difficulty_fit(candidate, context)
        novelty = self._calculate_novelty(candidate, context)
        improvement = self._calculate_expected_improvement(candidate, context)
        engagement = self._calculate_engagement(candidate, context)

        return (
            relevance * self._weights["relevance"] +
            difficulty_fit * self._weights["difficulty_fit"] +
            novelty * self._weights["novelty"] +
            improvement * self._weights["expected_improvement"] +
            engagement * self._weights["engagement"]
        )

    def _calculate_relevance(self, candidate: dict, context: dict) -> float:
        weak_skills = context.get("weak_skills", [])
        category = candidate.get("category", "")
        if category in weak_skills:
            return 0.9
        return 0.5

    def _calculate_difficulty_fit(self, candidate: dict, context: dict) -> float:
        user_level = context.get("overall_score", 50)
        difficulty = candidate.get("difficulty", "medium")
        diff_map = {"easy": 30, "medium": 55, "hard": 80, "expert": 95}
        target = diff_map.get(difficulty, 55)
        gap = abs(user_level - target)
        return max(0, 1 - gap / 50)

    def _calculate_novelty(self, candidate: dict, context: dict) -> float:
        recent = context.get("recent_categories", [])
        category = candidate.get("category", "")
        if category in recent:
            return 0.3
        return 0.8

    def _calculate_expected_improvement(self, candidate: dict, context: dict) -> float:
        return candidate.get("improvement_potential", 0.5)

    def _calculate_engagement(self, candidate: dict, context: dict) -> float:
        return 0.7

    def _calculate_confidence(self, candidate: dict, context: dict) -> float:
        data_points = context.get("data_points", 0)
        return min(0.95, 0.3 + data_points * 0.02)

    def _estimate_benefit(self, candidate: dict, context: dict) -> float:
        weak_skills = context.get("weak_skills", [])
        category = candidate.get("category", "")
        if category in weak_skills:
            return 8.0
        return 3.0

    def _generate_reasoning(self, candidate: dict, context: dict) -> str:
        weak_skills = context.get("weak_skills", [])
        category = candidate.get("category", "")
        reasons = []
        if category in weak_skills:
            reasons.append(f"Targets your weak area: {category}")
        reasons.append(f"Difficulty: {candidate.get('difficulty', 'medium')}")
        return ". ".join(reasons) + "."
