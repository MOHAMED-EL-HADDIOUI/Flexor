"""User Telemetry — Track user behavior for product validation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class TelemetryEvent:
    user_id: str
    event_type: str
    properties: dict[str, Any]
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class UserTelemetry:
    def __init__(self):
        self._events: list[TelemetryEvent] = []
        self._user_metrics: dict[str, dict] = {}

    def track_event(self, user_id: str, event_type: str, properties: dict | None = None):
        event = TelemetryEvent(user_id=user_id, event_type=event_type, properties=properties or {})
        self._events.append(event)

        if user_id not in self._user_metrics:
            self._user_metrics[user_id] = {"events": 0, "sessions": 0, "last_active": None}
        self._user_metrics[user_id]["events"] += 1
        self._user_metrics[user_id]["last_active"] = event.timestamp.isoformat()

    def get_user_metrics(self, user_id: str) -> dict:
        return self._user_metrics.get(user_id, {"events": 0, "sessions": 0, "last_active": None})

    def get_engagement(self, days: int = 30) -> dict:
        cutoff = datetime.now(timezone.utc).timestamp() - days * 86400
        recent_events = [e for e in self._events if e.timestamp.timestamp() > cutoff]
        active_users = set(e.user_id for e in recent_events)
        return {"active_users": len(active_users), "total_events": len(recent_events), "avg_events_per_user": round(len(recent_events) / max(len(active_users), 1), 1)}

    def get_retention(self, cohort_days: int = 30) -> dict:
        now = datetime.now(timezone.utc)
        cohort_start = now - timedelta(days=cohort_days)
        cohort_events = [e for e in self._events if e.timestamp >= cohort_start]
        cohort_users = set(e.user_id for e in cohort_events)
        active_in_last_7 = set(e.user_id for e in self._events if e.timestamp >= now - timedelta(days=7))
        retained = cohort_users & active_in_last_7
        return {"cohort_size": len(cohort_users), "retained": len(retained), "retention_rate": round(len(retained) / max(len(cohort_users), 1) * 100, 1)}


from datetime import timedelta
