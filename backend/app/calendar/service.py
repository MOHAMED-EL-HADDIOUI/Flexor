"""Calendar Service — Meetings, events, reminders, agenda generation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CalendarEvent:
    id: str
    title: str
    user_id: str
    event_type: str  # meeting, focus, reminder
    start_time: str
    end_time: str
    recurrence: str = ""
    reminder_minutes: int = 15
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CalendarService:
    def __init__(self):
        self._events: dict[str, CalendarEvent] = {}
        self._counter = 0

    async def create_event(self, title: str, user_id: str, event_type: str, start_time: str, end_time: str, recurrence: str = "") -> dict:
        self._counter += 1
        event = CalendarEvent(id=f"evt_{self._counter}", title=title, user_id=user_id, event_type=event_type, start_time=start_time, end_time=end_time, recurrence=recurrence)
        self._events[event.id] = event
        return {"event_id": event.id, "title": title, "start": start_time, "end": end_time}

    async def get_agenda(self, user_id: str, date: str) -> list[dict]:
        events = [e for e in self._events.values() if e.user_id == user_id]
        return [{"id": e.id, "title": e.title, "type": e.event_type, "start": e.start_time, "end": e.end_time} for e in events]

    async def generate_agenda_summary(self, user_id: str, date: str) -> dict:
        events = await self.get_agenda(user_id, date)
        meetings = [e for e in events if e["type"] == "meeting"]
        focus = [e for e in events if e["type"] == "focus"]
        return {
            "date": date,
            "total_events": len(events),
            "meetings": len(meetings),
            "focus_sessions": len(focus),
            "summary": f"You have {len(meetings)} meetings and {len(focus)} focus sessions today.",
        }

    async def extract_action_items(self, meeting_notes: str) -> list[dict]:
        action_items = []
        lines = meeting_notes.split("\n")
        for line in lines:
            if line.strip().startswith("- [ ]") or line.strip().startswith("TODO:"):
                action_items.append({"action": line.strip().lstrip("- [ ]TODO:").strip(), "status": "pending"})
        return action_items

    def get_events(self, user_id: str) -> list[dict]:
        events = [e for e in self._events.values() if e.user_id == user_id]
        return [{"id": e.id, "title": e.title, "type": e.event_type, "start": e.start_time, "end": e.end_time, "recurrence": e.recurrence} for e in events]
