"""Life OS Manager — Manage learning, productivity, knowledge, goals, habits, decisions."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class LifeState:
    user_id: str
    learning_goals: list[dict] = field(default_factory=list)
    productivity_metrics: dict[str, float] = field(default_factory=dict)
    knowledge_base: list[str] = field(default_factory=list)
    habits: list[dict] = field(default_factory=list)
    decisions: list[dict] = field(default_factory=list)
    last_updated: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class LifeOSManager:
    def __init__(self):
        self._states: dict[str, LifeState] = {}

    def get_state(self, user_id: str) -> LifeState:
        if user_id not in self._states:
            self._states[user_id] = LifeState(user_id=user_id)
        return self._states[user_id]

    async def track_learning(self, user_id: str, activity: dict) -> dict:
        state = self.get_state(user_id)
        state.learning_goals.append({**activity, "timestamp": datetime.now(timezone.utc).isoformat()})
        state.last_updated = datetime.now(timezone.utc)
        return {"total_learning_activities": len(state.learning_goals)}

    async def update_productivity(self, user_id: str, metrics: dict) -> dict:
        state = self.get_state(user_id)
        state.productivity_metrics.update(metrics)
        state.last_updated = datetime.now(timezone.utc)
        return {"metrics": state.productivity_metrics}

    async def add_knowledge(self, user_id: str, knowledge: str) -> dict:
        state = self.get_state(user_id)
        if knowledge not in state.knowledge_base:
            state.knowledge_base.append(knowledge)
        return {"total_knowledge": len(state.knowledge_base)}

    async def track_habit(self, user_id: str, habit: dict) -> dict:
        state = self.get_state(user_id)
        habit["streak"] = habit.get("streak", 0) + 1
        state.habits.append(habit)
        return {"habit": habit, "total_habits": len(state.habits)}

    async def record_decision(self, user_id: str, decision: dict) -> dict:
        state = self.get_state(user_id)
        decision["timestamp"] = datetime.now(timezone.utc).isoformat()
        state.decisions.append(decision)
        return {"total_decisions": len(state.decisions)}

    async def get_life_summary(self, user_id: str) -> dict:
        state = self.get_state(user_id)
        return {
            "user_id": user_id,
            "learning_activities": len(state.learning_goals),
            "knowledge_items": len(state.knowledge_base),
            "habits_tracked": len(state.habits),
            "decisions_recorded": len(state.decisions),
            "productivity_score": round(sum(state.productivity_metrics.values()) / max(len(state.productivity_metrics), 1), 1),
        }
