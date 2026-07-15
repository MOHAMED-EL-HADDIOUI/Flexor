"""Decision Engine — Choose optimal actions and explain decisions."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Decision:
    id: str
    action: str
    reasoning: str
    confidence: float
    alternatives: list[str]
    uncertainty: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DecisionEngine:
    def __init__(self):
        self._decisions: list[Decision] = []
        self._counter = 0

    async def decide(self, options: list[dict], context: dict) -> Decision:
        self._counter += 1

        scored_options = []
        for option in options:
            score = self._score_option(option, context)
            scored_options.append((option, score))

        scored_options.sort(key=lambda x: x[1], reverse=True)
        best = scored_options[0] if scored_options else ({"action": "none"}, 0)

        alternatives = [opt["action"] for opt, _ in scored_options[1:3]]

        decision = Decision(
            id=f"decision_{self._counter}",
            action=best[0].get("action", "none"),
            reasoning=self._generate_reasoning(best[0], context),
            confidence=min(0.95, best[1]),
            alternatives=alternatives,
            uncertainty=1 - min(0.95, best[1]),
        )

        self._decisions.append(decision)
        return decision

    def _score_option(self, option: dict, context: dict) -> float:
        score = 0.5
        if option.get("relevance", 0) > 0.7:
            score += 0.2
        if option.get("expected_benefit", 0) > 5:
            score += 0.15
        if option.get("confidence", 0) > 0.8:
            score += 0.1
        return min(0.95, score)

    def _generate_reasoning(self, option: dict, context: dict) -> str:
        reasons = []
        if option.get("relevance", 0) > 0.7:
            reasons.append("high relevance to current context")
        if option.get("expected_benefit", 0) > 5:
            reasons.append("significant expected benefit")
        return ". ".join(reasons) if reasons else "Selected based on overall scoring"

    def get_decision_history(self, limit: int = 20) -> list[dict]:
        return [{"id": d.id, "action": d.action, "confidence": d.confidence, "reasoning": d.reasoning} for d in self._decisions[-limit:]]

    def get_metrics(self) -> dict:
        if not self._decisions:
            return {"total": 0}
        confidences = [d.confidence for d in self._decisions]
        return {"total": len(self._decisions), "avg_confidence": round(sum(confidences) / len(confidences), 2)}


decision_engine = DecisionEngine()
