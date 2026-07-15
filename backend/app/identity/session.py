"""Session Manager — Session lifecycle and device tracking."""
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Any
import secrets


@dataclass
class Session:
    id: str
    user_id: str
    device_info: dict
    ip_address: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    expires_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc) + timedelta(hours=24))
    is_active: bool = True


class SessionManager:
    def __init__(self):
        self._sessions: dict[str, Session] = {}

    def create_session(self, user_id: str, device_info: dict, ip_address: str = "") -> Session:
        session_id = secrets.token_urlsafe(32)
        session = Session(id=session_id, user_id=user_id, device_info=device_info, ip_address=ip_address)
        self._sessions[session_id] = session
        return session

    def validate_session(self, session_id: str) -> dict:
        session = self._sessions.get(session_id)
        if not session:
            return {"valid": False, "reason": "Session not found"}
        if not session.is_active:
            return {"valid": False, "reason": "Session deactivated"}
        if datetime.now(timezone.utc) > session.expires_at:
            session.is_active = False
            return {"valid": False, "reason": "Session expired"}
        return {"valid": True, "user_id": session.user_id}

    def invalidate_session(self, session_id: str):
        session = self._sessions.get(session_id)
        if session:
            session.is_active = False

    def invalidate_all_user_sessions(self, user_id: str):
        for session in self._sessions.values():
            if session.user_id == user_id:
                session.is_active = False

    def get_user_sessions(self, user_id: str) -> list[dict]:
        sessions = [s for s in self._sessions.values() if s.user_id == user_id]
        return [{"id": s.id, "device": s.device_info, "ip": s.ip_address, "created": s.created_at.isoformat(), "active": s.is_active} for s in sessions]

    def get_active_sessions(self) -> int:
        return len([s for s in self._sessions.values() if s.is_active])
