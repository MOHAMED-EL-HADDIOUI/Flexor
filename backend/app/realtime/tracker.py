"""Realtime Tracker — Real-time user state tracking."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import asyncio


@dataclass
class UserState:
    user_id: str
    status: str = "idle"  # idle, active, challenged, coaching
    current_activity: str = ""
    started_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    metadata: dict[str, Any] = field(default_factory=dict)


class RealtimeTracker:
    def __init__(self):
        self._states: dict[str, UserState] = {}
        self._subscribers: list = []
        self._alerts: list[dict] = []

    def update_state(self, user_id: str, status: str, activity: str = "", metadata: dict | None = None):
        self._states[user_id] = UserState(user_id=user_id, status=status, current_activity=activity, metadata=metadata or {})

    def get_state(self, user_id: str) -> dict:
        state = self._states.get(user_id)
        if not state:
            return {"user_id": user_id, "status": "unknown"}
        return {"user_id": state.user_id, "status": state.status, "activity": state.current_activity, "since": state.started_at.isoformat()}

    def get_all_states(self) -> list[dict]:
        return [self.get_state(uid) for uid in self._states]

    def get_active_users(self) -> list[str]:
        return [uid for uid, state in self._states.items() if state.status == "active"]

    def add_alert(self, alert_type: str, message: str, severity: str = "info"):
        self._alerts.append({"type": alert_type, "message": message, "severity": severity, "timestamp": datetime.now(timezone.utc).isoformat()})

    def get_alerts(self, limit: int = 20) -> list[dict]:
        return self._alerts[-limit:]


realtime_tracker = RealtimeTracker()
