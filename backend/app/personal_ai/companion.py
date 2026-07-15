"""Personal AI Companion — Lifelong user relationship, memory continuity, proactive assistance."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CompanionState:
    user_id: str
    relationship_days: int = 0
    total_interactions: int = 0
    goals: list[dict] = field(default_factory=list)
    preferences: dict[str, Any] = field(default_factory=dict)
    memory_highlights: list[dict] = field(default_factory=list)
    last_interaction: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class PersonalAICompanion:
    def __init__(self):
        self._companions: dict[str, CompanionState] = {}

    def get_or_create(self, user_id: str) -> CompanionState:
        if user_id not in self._companions:
            self._companions[user_id] = CompanionState(user_id=user_id)
        return self._companions[user_id]

    async def daily_briefing(self, user_id: str, context: dict) -> dict:
        companion = self.get_or_create(user_id)
        companion.total_interactions += 1
        companion.last_interaction = datetime.now(timezone.utc)

        briefing = {
            "user_id": user_id,
            "greeting": self._generate_greeting(companion),
            "streak": context.get("streak_days", 0),
            "today_focus": context.get("weak_skills", [])[:2],
            "goal_progress": self._summarize_goals(companion),
            "suggestion": self._generate_suggestion(context),
            "memory_highlight": self._get_memory_highlight(companion),
        }

        return briefing

    async def track_goal(self, user_id: str, goal: dict) -> dict:
        companion = self.get_or_create(user_id)
        goal["created_at"] = datetime.now(timezone.utc).isoformat()
        goal["progress"] = 0
        companion.goals.append(goal)
        return {"goal": goal, "total_goals": len(companion.goals)}

    async def update_goal_progress(self, user_id: str, goal_index: int, progress: float) -> dict:
        companion = self.get_or_create(user_id)
        if 0 <= goal_index < len(companion.goals):
            companion.goals[goal_index]["progress"] = min(100, progress)
            return {"goal": companion.goals[goal_index]}
        return {"error": "Goal not found"}

    async def proactive_assist(self, user_id: str, context: dict) -> dict:
        suggestions = []
        if context.get("days_since_last_activity", 0) > 3:
            suggestions.append({"type": "re_engagement", "message": "It's been a while! Ready for a mental rep?"})
        if context.get("streak_days", 0) > 7:
            suggestions.append({"type": "celebration", "message": f"Amazing {context['streak_days']}-day streak!"})
        if context.get("recent_score", 50) < 40:
            suggestions.append({"type": "encouragement", "message": "Every attempt helps you grow. Keep going!"})
        return {"suggestions": suggestions}

    async def get_companion_profile(self, user_id: str) -> dict:
        companion = self.get_or_create(user_id)
        return {
            "user_id": user_id,
            "relationship_days": companion.relationship_days,
            "total_interactions": companion.total_interactions,
            "goals": len(companion.goals),
            "active_goals": len([g for g in companion.goals if g.get("progress", 0) < 100]),
        }

    def _generate_greeting(self, companion: CompanionState) -> str:
        hour = datetime.now(timezone.utc).hour
        if hour < 12:
            return "Good morning! Ready to train your brain?"
        elif hour < 18:
            return "Good afternoon! Time for a mental challenge?"
        else:
            return "Good evening! Let's keep the momentum going."

    def _summarize_goals(self, companion: CompanionState) -> dict:
        active = [g for g in companion.goals if g.get("progress", 0) < 100]
        completed = [g for g in companion.goals if g.get("progress", 0) >= 100]
        return {"active": len(active), "completed": len(completed)}

    def _generate_suggestion(self, context: dict) -> str:
        if context.get("weak_skills"):
            return f"Focus on {context['weak_skills'][0]} today"
        return "Try a new challenge category"

    def _get_memory_highlight(self, companion: CompanionState) -> str:
        if companion.memory_highlights:
            return companion.memory_highlights[-1].get("text", "Your journey continues!")
        return "Welcome to your cognitive journey!"
