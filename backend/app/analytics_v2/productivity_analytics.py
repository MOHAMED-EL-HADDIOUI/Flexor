"""Productivity Analytics — Comprehensive productivity metrics."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class ProductivityAnalytics:
    def __init__(self):
        self._events: list[dict] = []
        self._user_metrics: dict[str, dict] = {}

    def track_event(self, user_id: str, event_type: str, value: float = 1.0, metadata: dict | None = None):
        event = {
            "user_id": user_id,
            "event_type": event_type,
            "value": value,
            "metadata": metadata or {},
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self._events.append(event)

        if user_id not in self._user_metrics:
            self._user_metrics[user_id] = {"events": 0, "total_value": 0}
        self._user_metrics[user_id]["events"] += 1
        self._user_metrics[user_id]["total_value"] += value

    async def get_productivity_score(self, user_id: str) -> dict:
        user_events = [e for e in self._events if e["user_id"] == user_id]
        if not user_events:
            return {"score": 0, "events": 0}

        total_value = sum(e["value"] for e in user_events)
        event_count = len(user_events)
        score = min(100, total_value * 10)

        return {"score": round(score, 1), "events": event_count, "total_value": round(total_value, 1)}

    async def get_focus_analytics(self, user_id: str) -> dict:
        focus_events = [e for e in self._events if e["user_id"] == user_id and e["event_type"] == "focus_session"]
        total_minutes = sum(e.get("value", 0) for e in focus_events)
        return {"total_focus_minutes": total_minutes, "sessions": len(focus_events), "avg_session_length": round(total_minutes / max(len(focus_events), 1), 1)}

    async def get_learning_analytics(self, user_id: str) -> dict:
        learning_events = [e for e in self._events if e["user_id"] == user_id and e["event_type"] in ("challenge_completed", "learning_path")]
        return {"total_learning_events": len(learning_events), "challenges_completed": len([e for e in learning_events if e["event_type"] == "challenge_completed"])}

    async def get_knowledge_analytics(self, user_id: str) -> dict:
        knowledge_events = [e for e in self._events if e["user_id"] == user_id and e["event_type"] in ("note_created", "note_updated", "search")]
        return {"total_knowledge_events": len(knowledge_events), "notes_created": len([e for e in knowledge_events if e["event_type"] == "note_created"])}

    async def get_collaboration_analytics(self, user_id: str) -> dict:
        collab_events = [e for e in self._events if e["user_id"] == user_id and e["event_type"] in ("comment", "mention", "workspace_activity")]
        return {"total_collaboration_events": len(collab_events)}

    def get_all_metrics(self, user_id: str) -> dict:
        user_events = [e for e in self._events if e["user_id"] == user_id]
        return {"total_events": len(user_events), "event_types": list(set(e["event_type"] for e in user_events))}


analytics_v2 = ProductivityAnalytics()
