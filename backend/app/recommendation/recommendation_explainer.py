"""Recommendation Explainer — Generate explanations for recommendations."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Explanation:
    recommendation: str
    confidence_score: float
    expected_benefit: float
    reasoning: str
    supporting_data: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "recommendation": self.recommendation,
            "confidence_score": self.confidence_score,
            "expected_benefit": self.expected_benefit,
            "reasoning": self.reasoning,
            "supporting_data": self.supporting_data,
        }


class RecommendationExplainer:
    def explain(self, recommendation: dict, user_context: dict) -> Explanation:
        rec_type = recommendation.get("type", "challenge")
        category = recommendation.get("category", "")
        difficulty = recommendation.get("difficulty", "medium")

        weak_skills = user_context.get("weak_skills", [])
        overall_score = user_context.get("overall_score", 50)

        reasoning_parts = []
        if category in weak_skills:
            reasoning_parts.append(f"This {rec_type} targets your weak area: {category}")

        if difficulty == "hard" and overall_score > 70:
            reasoning_parts.append("You're ready for advanced challenges")
        elif difficulty == "easy" and overall_score < 40:
            reasoning_parts.append("Building foundational skills first")

        reasoning = ". ".join(reasoning_parts) if reasoning_parts else f"Recommended based on your learning profile"

        confidence = min(0.95, 0.5 + len(user_context.get("history", [])) * 0.02)
        benefit = 7.0 if category in weak_skills else 3.0

        return Explanation(
            recommendation=f"{rec_type}: {category} ({difficulty})",
            confidence_score=round(confidence, 2),
            expected_benefit=round(benefit, 1),
            reasoning=reasoning,
            supporting_data={"category": category, "difficulty": difficulty, "weak_skills": weak_skills},
        )
