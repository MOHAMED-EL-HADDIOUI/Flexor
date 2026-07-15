"""Cognitive Coach Agent — Creates daily plans, gives feedback, motivates."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AgentAction:
    agent_id: str
    action_type: str
    target: str
    parameters: dict
    result: dict = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CognitiveCoachAgent:
    def __init__(self):
        self.agent_id = "cognitive_coach"
        self.memory: list[dict] = []
        self.actions: list[AgentAction] = []
        self.metrics = {"plans_created": 0, "feedback_given": 0, "motivations_sent": 0}

    async def create_daily_plan(self, user_id: str, profile: dict) -> dict:
        weak_skills = [k for k, v in profile.get("dimensions", {}).items() if v.get("score", 50) < 50]
        plan = {
            "user_id": user_id,
            "date": datetime.now(timezone.utc).date().isoformat(),
            "focus_areas": weak_skills[:3],
            "challenges": [],
            "goals": [],
            "motivation": self._generate_motivation(profile),
        }

        self.actions.append(AgentAction(agent_id=self.agent_id, action_type="create_plan", target=user_id, parameters={"plan": plan}))
        self.metrics["plans_created"] += 1
        self.memory.append({"type": "plan", "user_id": user_id, "date": plan["date"]})
        return plan

    async def give_feedback(self, user_id: str, attempt: dict) -> dict:
        score = attempt.get("overall_score", 50)
        feedback = {
            "user_id": user_id,
            "score": score,
            "message": self._generate_feedback(score),
            "suggestions": self._generate_suggestions(attempt),
        }

        self.actions.append(AgentAction(agent_id=self.agent_id, action_type="give_feedback", target=user_id, parameters=feedback))
        self.metrics["feedback_given"] += 1
        return feedback

    async def motivate(self, user_id: str, context: dict) -> str:
        motivation = self._generate_motivation(context)
        self.actions.append(AgentAction(agent_id=self.agent_id, action_type="motivate", target=user_id, parameters={"motivation": motivation}))
        self.metrics["motivations_sent"] += 1
        return motivation

    def _generate_feedback(self, score: float) -> str:
        if score >= 80:
            return "Excellent work! You're showing strong improvement."
        elif score >= 60:
            return "Good effort! Keep pushing to improve further."
        elif score >= 40:
            return "Decent attempt. Focus on understanding the core concepts."
        else:
            return "Keep practicing! Every attempt helps you grow."

    def _generate_suggestions(self, attempt: dict) -> list[str]:
        suggestions = []
        if attempt.get("accuracy_score", 50) < 50:
            suggestions.append("Review the fundamentals before retrying")
        if attempt.get("reasoning_score", 50) < 50:
            suggestions.append("Try breaking the problem into smaller steps")
        return suggestions

    def _generate_motivation(self, context: dict) -> str:
        streak = context.get("streak_days", 0)
        if streak > 7:
            return f"Amazing {streak}-day streak! Keep the momentum going!"
        elif streak > 3:
            return f"Great {streak}-day streak! You're building a strong habit."
        else:
            return "Every challenge is a step forward. Keep going!"

    def get_memory(self) -> list[dict]:
        return self.memory[-50:]

    def get_actions(self) -> list[dict]:
        return [{"type": a.action_type, "target": a.target, "timestamp": a.timestamp.isoformat()} for a in self.actions[-50:]]

    def get_metrics(self) -> dict:
        return self.metrics
