"""Activity Feed — Track team activity and events."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ActivityEvent:
    id: str
    workspace_id: str
    user_id: str
    event_type: str
    description: str
    metadata: dict = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ActivityFeed:
    def __init__(self):
        self._events: list[ActivityEvent] = []
        self._counter = 0

    async def record_event(self, workspace_id: str, user_id: str, event_type: str, description: str, metadata: dict | None = None) -> dict:
        self._counter += 1
        event = ActivityEvent(id=f"evt_{self._counter}", workspace_id=workspace_id, user_id=user_id, event_type=event_type, description=description, metadata=metadata or {})
        self._events.append(event)
        return {"event_id": event.id, "type": event_type}

    def get_feed(self, workspace_id: str, limit: int = 20) -> list[dict]:
        events = [e for e in self._events if e.workspace_id == workspace_id]
        events.sort(key=lambda e: e.timestamp, reverse=True)
        return [{"id": e.id, "user_id": e.user_id, "type": e.event_type, "description": e.description, "timestamp": e.timestamp.isoformat()} for e in events[:limit]]

    def get_user_activity(self, user_id: str, limit: int = 20) -> list[dict]:
        events = [e for e in self._events if e.user_id == user_id]
        events.sort(key=lambda e: e.timestamp, reverse=True)
        return [{"id": e.id, "workspace_id": e.workspace_id, "type": e.event_type, "description": e.description} for e in events[:limit]]
