"""Cognitive Assistant — Proactive assistance, decision support, knowledge acceleration."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AssistanceAction:
    id: str
    action_type: str
    description: str
    context: dict
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CognitiveAssistant:
    def __init__(self):
        self._actions: list[AssistanceAction] = []
        self._user_contexts: dict[str, dict] = {}
        self._counter = 0

    async def proactive_assist(self, user_id: str, context: dict) -> dict:
        self._user_contexts[user_id] = context
        suggestions = []

        if context.get("focus_duration", 0) > 3600:
            suggestions.append({"type": "break_reminder", "message": "You've been focused for over an hour. Consider a short break."})

        if context.get("pending_tasks", 0) > 5:
            suggestions.append({"type": "task_prioritization", "message": f"You have {context['pending_tasks']} pending tasks. Let me help prioritize."})

        if context.get("meeting_in_15min", False):
            suggestions.append({"type": "meeting_prep", "message": "Meeting in 15 minutes. Would you like me to prepare notes?"})

        return {"suggestions": suggestions}

    async def decision_support(self, user_id: str, decision: dict) -> dict:
        self._counter += 1
        self._actions.append(AssistanceAction(
            id=f"action_{self._counter}",
            action_type="decision_support",
            description=f"Providing support for: {decision.get('description', 'unknown')}",
            context=decision,
        ))

        return {
            "decision": decision.get("description"),
            "factors": decision.get("factors", []),
            "recommendation": "Consider the long-term implications",
            "confidence": 0.75,
        }

    async def knowledge_acceleration(self, user_id: str, topic: str) -> dict:
        return {
            "topic": topic,
            "key_concepts": [f"Concept {i+1}" for i in range(3)],
            "learning_path": ["Start with fundamentals", "Practice with examples", "Apply to real problems"],
            "estimated_time": "2 hours",
        }

    def get_actions(self) -> list[dict]:
        return [{"id": a.id, "type": a.action_type, "description": a.description} for a in self._actions[-20:]]
