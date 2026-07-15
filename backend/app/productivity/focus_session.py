"""Focus Session Manager — Track and manage focus sessions."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class FocusSession:
    id: str
    user_id: str
    duration_minutes: int
    task: str
    completed: bool = False
    started_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    ended_at: datetime | None = None


class FocusSessionManager:
    def __init__(self):
        self._sessions: list[FocusSession] = []
        self._counter = 0

    async def start_session(self, user_id: str, task: str, duration_minutes: int = 25) -> dict:
        self._counter += 1
        session = FocusSession(id=f"fs_{self._counter}", user_id=user_id, duration_minutes=duration_minutes, task=task)
        self._sessions.append(session)
        return {"session_id": session.id, "task": task, "duration": duration_minutes}

    async def end_session(self, session_id: str) -> dict:
        session = next((s for s in self._sessions if s.id == session_id), None)
        if not session:
            return {"error": "Session not found"}
        session.completed = True
        session.ended_at = datetime.now(timezone.utc)
        actual_duration = (session.ended_at - session.started_at).total_seconds() / 60
        return {"session_id": session_id, "completed": True, "actual_minutes": round(actual_duration, 1)}

    def get_sessions(self, user_id: str, limit: int = 10) -> list[dict]:
        sessions = [s for s in self._sessions if s.user_id == user_id]
        return [{"id": s.id, "task": s.task, "duration": s.duration_minutes, "completed": s.completed} for s in sessions[-limit:]]

    def get_stats(self, user_id: str) -> dict:
        sessions = [s for s in self._sessions if s.user_id == user_id]
        completed = [s for s in sessions if s.completed]
        total_minutes = sum(s.duration_minutes for s in completed)
        return {"total_sessions": len(sessions), "completed": len(completed), "total_minutes": total_minutes}
