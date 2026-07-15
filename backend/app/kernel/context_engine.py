"""Context Engine — Track user goals, activity, and cognitive state."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Context:
    user_id: str
    goals: list[str] = field(default_factory=list)
    current_activity: str = ""
    cognitive_state: dict[str, Any] = field(default_factory=dict)
    historical_patterns: list[dict] = field(default_factory=list)
    session_start: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ContextEngine:
    def __init__(self):
        self._contexts: dict[str, Context] = {}

    def get_context(self, user_id: str) -> Context:
        if user_id not in self._contexts:
            self._contexts[user_id] = Context(user_id=user_id)
        return self._contexts[user_id]

    def update_context(self, user_id: str, **kwargs):
        context = self.get_context(user_id)
        for key, value in kwargs.items():
            if hasattr(context, key):
                setattr(context, key, value)

    def add_goal(self, user_id: str, goal: str):
        context = self.get_context(user_id)
        if goal not in context.goals:
            context.goals.append(goal)

    def remove_goal(self, user_id: str, goal: str):
        context = self.get_context(user_id)
        context.goals = [g for g in context.goals if g != goal]

    def set_activity(self, user_id: str, activity: str):
        context = self.get_context(user_id)
        context.current_activity = activity

    def update_cognitive_state(self, user_id: str, state: dict):
        context = self.get_context(user_id)
        context.cognitive_state.update(state)

    def add_pattern(self, user_id: str, pattern: dict):
        context = self.get_context(user_id)
        context.historical_patterns.append(pattern)
        if len(context.historical_patterns) > 100:
            context.historical_patterns = context.historical_patterns[-100:]

    def get_full_context(self, user_id: str) -> dict:
        context = self.get_context(user_id)
        return {
            "user_id": user_id,
            "goals": context.goals,
            "activity": context.current_activity,
            "cognitive_state": context.cognitive_state,
            "patterns_count": len(context.historical_patterns),
            "session_duration": (datetime.now(timezone.utc) - context.session_start).total_seconds(),
        }
