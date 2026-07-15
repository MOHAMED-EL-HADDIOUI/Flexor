"""Explainer — Generate explanations for recommendations and scores."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Explanation:
    why_now: str
    why_me: str
    why_this: str
    evidence: list[str]
    consequence: str
    confidence: float = 0.8

    def to_dict(self) -> dict:
        return {
            "why_now": self.why_now,
            "why_me": self.why_me,
            "why_this": self.why_this,
            "evidence": self.evidence,
            "consequence": self.consequence,
            "confidence": self.confidence,
        }


class Explainer:
    def explain_recommendation(self, recommendation: dict, profile: dict, history: list[dict]) -> Explanation:
        dim = recommendation.get("target_dimension", "this skill")
        current_score = profile.get("dimensions", {}).get(dim, {}).get("score", 50)
        trend = profile.get("dimensions", {}).get(dim, {}).get("trend", "stable")

        why_now = f"Your {dim.replace('_', ' ')} score is {current_score:.0f}"
        if trend == "declining":
            why_now += " and has been declining"
        elif trend == "stable":
            why_now += " and hasn't improved recently"

        why_me = f"You have {len([h for h in history if h.get('score', 0) < 60])} recent attempts below 60 in this area"

        why_this = f"This challenge specifically targets {dim.replace('_', ' ')} improvement"

        evidence = [f"Current score: {current_score:.0f}", f"Trend: {trend}"]
        if current_score < 40:
            evidence.append("Score below 40 — high priority")
        if trend == "declining":
            evidence.append("Declining trend detected")

        consequence = f"Without practice, your {dim.replace('_', ' ')} skills may decay 15% in 2 weeks"

        return Explanation(why_now=why_now, why_me=why_me, why_this=why_this, evidence=evidence, consequence=consequence)

    def explain_score(self, dimension: str, score: float, history: list[dict]) -> Explanation:
        recent_scores = [h.get("score", 50) for h in history[-5:]]
        avg_recent = sum(recent_scores) / len(recent_scores) if recent_scores else 50
        change = score - avg_recent

        why_now = f"Your {dimension.replace('_', ' ')} score is {score:.0f}"
        if change > 5:
            why_now += f" (+{change:.0f} from recent average)"
        elif change < -5:
            why_now += f" ({change:.0f} from recent average)"

        why_me = f"Based on {len(history)} attempts in this area"
        why_this = f"Score calculated from accuracy, reasoning, and independence metrics"

        evidence = [f"Recent average: {avg_recent:.0f}", f"Change: {change:+.0f}"]
        consequence = "Maintain practice to preserve this skill level"

        return Explanation(why_now=why_now, why_me=why_me, why_this=why_this, evidence=evidence, consequence=consequence)

    def explain_decay(self, dimension: str, retention: float, days_since: int) -> Explanation:
        why_now = f"Your {dimension.replace('_', ' ')} retention is {retention*100:.0f}% after {days_since} days"
        why_me = f"You haven't practiced {dimension.replace('_', ' ')} in {days_since} days"
        why_this = f"Ebbinghaus forgetting curve predicts {retention*100:.0f}% retention"

        evidence = [f"Days since practice: {days_since}", f"Retention rate: {retention*100:.0f}%"]
        if retention < 0.5:
            evidence.append("Critical: below 50% retention")

        consequence = f"If you don't practice soon, your {dimension.replace('_', ' ')} score may drop to {50*retention:.0f}"

        return Explanation(why_now=why_now, why_me=why_me, why_this=why_this, evidence=evidence, consequence=consequence)
