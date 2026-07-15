"""SMART Goal Manager — Specific, Measurable, Achievable, Relevant, Time-bound goals."""
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Any


@dataclass
class Goal:
    id: str
    user_id: str
    title: str
    description: str
    target_value: float
    current_value: float = 0
    deadline: str = ""
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class SmartGoalManager:
    def __init__(self):
        self._goals: dict[str, Goal] = {}
        self._counter = 0

    async def create_goal(self, user_id: str, title: str, description: str, target_value: float, deadline: str = "") -> dict:
        self._counter += 1
        goal = Goal(id=f"goal_{self._counter}", user_id=user_id, title=title, description=description, target_value=target_value, deadline=deadline)
        self._goals[goal.id] = goal
        return {"goal_id": goal.id, "title": title, "target": target_value, "deadline": deadline}

    async def update_progress(self, goal_id: str, value: float) -> dict:
        goal = self._goals.get(goal_id)
        if not goal:
            return {"error": "Goal not found"}
        goal.current_value = min(goal.target_value, value)
        if goal.current_value >= goal.target_value:
            goal.status = "completed"
        progress = (goal.current_value / max(goal.target_value, 1)) * 100
        return {"goal_id": goal_id, "progress": round(progress, 1), "status": goal.status}

    async def get_progress_prediction(self, goal_id: str) -> dict:
        goal = self._goals.get(goal_id)
        if not goal:
            return {"error": "Goal not found"}
        if goal.status == "completed":
            return {"goal_id": goal_id, "status": "completed", "predicted_completion": "already achieved"}

        progress = (goal.current_value / max(goal.target_value, 1)) * 100
        if goal.deadline:
            deadline = datetime.fromisoformat(goal.deadline)
            days_left = (deadline - datetime.now(timezone.utc)).days
            rate = (100 - progress) / max(days_left, 1)
            return {"goal_id": goal_id, "progress": round(progress, 1), "days_left": days_left, "daily_rate_needed": round(rate, 1), "on_track": rate < 5}
        return {"goal_id": goal_id, "progress": round(progress, 1), "status": "active"}

    def get_goals(self, user_id: str) -> list[dict]:
        goals = [g for g in self._goals.values() if g.user_id == user_id]
        return [{"id": g.id, "title": g.title, "target": g.target_value, "current": g.current_value, "progress": round(g.current_value / max(g.target_value, 1) * 100, 1), "status": g.status} for g in goals]

    def get_accountability_report(self, user_id: str) -> dict:
        goals = [g for g in self._goals.values() if g.user_id == user_id]
        active = [g for g in goals if g.status == "active"]
        completed = [g for g in goals if g.status == "completed"]
        avg_progress = sum(g.current_value / max(g.target_value, 1) for g in active) / max(len(active), 1) * 100 if active else 0
        return {"total_goals": len(goals), "active": len(active), "completed": len(completed), "avg_progress": round(avg_progress, 1)}
