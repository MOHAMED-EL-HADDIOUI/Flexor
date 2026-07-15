"""Cognitive Kernel — Central intelligence layer."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class UserState:
    user_id: str
    status: str = "idle"
    cognitive_state: dict[str, Any] = field(default_factory=dict)
    goals: list[str] = field(default_factory=list)
    current_activity: str = ""
    last_updated: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CognitiveKernel:
    def __init__(self):
        self._user_states: dict[str, UserState] = {}
        self._decisions: list[dict] = []
        self._ai_coordination: dict[str, Any] = {}

    def get_user_state(self, user_id: str) -> UserState:
        if user_id not in self._user_states:
            self._user_states[user_id] = UserState(user_id=user_id)
        return self._user_states[user_id]

    def update_user_state(self, user_id: str, **kwargs):
        state = self.get_user_state(user_id)
        for key, value in kwargs.items():
            if hasattr(state, key):
                setattr(state, key, value)
        state.last_updated = datetime.now(timezone.utc)

    async def coordinate_ai(self, user_id: str, request: dict) -> dict:
        state = self.get_user_state(user_id)
        context = {"user_state": state.cognitive_state, "goals": state.goals, "activity": state.current_activity}

        decision = await self._make_decision(request, context)
        self._decisions.append({"user_id": user_id, "request": request, "decision": decision, "timestamp": datetime.now(timezone.utc).isoformat()})

        return {"decision": decision, "context": context}

    async def _make_decision(self, request: dict, context: dict) -> dict:
        request_type = request.get("type", "unknown")

        if request_type == "challenge_recommendation":
            return {"action": "recommend_challenge", "reasoning": "Based on cognitive state and goals"}
        elif request_type == "coaching":
            return {"action": "provide_coaching", "reasoning": "User needs guidance"}
        elif request_type == "analysis":
            return {"action": "analyze_performance", "reasoning": "Analyzing user patterns"}
        else:
            return {"action": "default", "reasoning": "Standard processing"}

    def get_decision_history(self, limit: int = 20) -> list[dict]:
        return self._decisions[-limit:]

    def get_metrics(self) -> dict:
        return {
            "active_users": len([s for s in self._user_states.values() if s.status != "idle"]),
            "total_decisions": len(self._decisions),
            "total_users": len(self._user_states),
        }


cognitive_kernel = CognitiveKernel()
