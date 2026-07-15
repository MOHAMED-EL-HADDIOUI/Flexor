"""Habit Tracker — Track habits, streaks, reminders."""
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Any


@dataclass
class Habit:
    id: str
    user_id: str
    name: str
    frequency: str  # daily, weekly
    streak: int = 0
    last_completed: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class HabitTracker:
    def __init__(self):
        self._habits: dict[str, Habit] = {}
        self._completions: list[dict] = []
        self._counter = 0

    async def create_habit(self, user_id: str, name: str, frequency: str = "daily") -> dict:
        self._counter += 1
        habit = Habit(id=f"habit_{self._counter}", user_id=user_id, name=name, frequency=frequency)
        self._habits[habit.id] = habit
        return {"habit_id": habit.id, "name": name, "frequency": frequency}

    async def complete_habit(self, habit_id: str) -> dict:
        habit = self._habits.get(habit_id)
        if not habit:
            return {"error": "Habit not found"}

        today = datetime.now(timezone.utc).date().isoformat()
        if habit.last_completed == today:
            return {"habit_id": habit_id, "streak": habit.streak, "message": "Already completed today"}

        yesterday = (datetime.now(timezone.utc) - timedelta(days=1)).date().isoformat()
        if habit.last_completed == yesterday:
            habit.streak += 1
        else:
            habit.streak = 1

        habit.last_completed = today
        self._completions.append({"habit_id": habit_id, "date": today, "streak": habit.streak})

        return {"habit_id": habit_id, "streak": habit.streak, "completed": True}

    def get_habits(self, user_id: str) -> list[dict]:
        habits = [h for h in self._habits.values() if h.user_id == user_id]
        today = datetime.now(timezone.utc).date().isoformat()
        return [{"id": h.id, "name": h.name, "frequency": h.frequency, "streak": h.streak, "completed_today": h.last_completed == today} for h in habits]

    def get_stats(self, user_id: str) -> dict:
        habits = [h for h in self._habits.values() if h.user_id == user_id]
        total_streak = sum(h.streak for h in habits)
        avg_streak = total_streak / max(len(habits), 1)
        return {"total_habits": len(habits), "total_streak": total_streak, "avg_streak": round(avg_streak, 1)}
