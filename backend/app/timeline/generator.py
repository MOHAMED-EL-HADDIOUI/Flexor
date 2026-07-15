"""Timeline Generator — Create daily cognitive replay from events."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.telemetry import TelemetryEvent, ActivitySession
from app.models.challenge import ChallengeAttempt, AttemptStatus


class TimelineGenerator:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def generate_day(self, user_id: str, date: datetime | None = None) -> list[dict]:
        if date is None:
            date = datetime.now(timezone.utc).date()
        day_start = datetime.combine(date, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)

        events = await self._get_all_events(user_id, day_start, day_end)
        timeline = []

        # Sort by timestamp
        events.sort(key=lambda e: e["timestamp"])

        for event in events:
            timeline.append({
                "time": event["timestamp"].strftime("%H:%M"),
                "type": event["type"],
                "title": event["title"],
                "description": event.get("description", ""),
                "duration": event.get("duration"),
                "source": event.get("source", ""),
                "metadata": event.get("metadata", {}),
            })

        return timeline

    async def generate_range(self, user_id: str, start_date: datetime, end_date: datetime) -> dict:
        result = {}
        current = start_date.date()
        while current <= end_date.date():
            result[current.isoformat()] = await self.generate_day(user_id, current)
            current += timedelta(days=1)
        return result

    async def get_stats(self, user_id: str, days: int = 7) -> dict:
        now = datetime.now(timezone.utc)
        start = now - timedelta(days=days)

        events = await self._get_all_events(user_id, start, now)

        stats = {
            "total_events": len(events),
            "event_types": {},
            "sources": {},
            "daily_average": len(events) / max(days, 1),
        }

        for event in events:
            t = event["type"]
            s = event.get("source", "unknown")
            stats["event_types"][t] = stats["event_types"].get(t, 0) + 1
            stats["sources"][s] = stats["sources"].get(s, 0) + 1

        return stats

    async def _get_all_events(self, user_id: str, start: datetime, end: datetime) -> list[dict]:
        events = []

        # Telemetry events
        result = await self.db.execute(
            select(TelemetryEvent).where(
                TelemetryEvent.user_id == user_id,
                TelemetryEvent.timestamp >= start,
                TelemetryEvent.timestamp < end,
            ).order_by(TelemetryEvent.timestamp)
        )
        for e in result.scalars().all():
            events.append({
                "timestamp": e.timestamp,
                "type": e.event_type,
                "title": self._format_event_title(e.event_type),
                "duration": e.duration_seconds,
                "source": e.source,
                "metadata": e.metadata or {},
            })

        # Activity sessions
        result = await self.db.execute(
            select(ActivitySession).where(
                ActivitySession.user_id == user_id,
                ActivitySession.started_at >= start,
                ActivitySession.started_at < end,
            ).order_by(ActivitySession.started_at)
        )
        for s in result.scalars().all():
            events.append({
                "timestamp": s.started_at,
                "type": f"session_{s.session_type}",
                "title": f"Started {s.session_type.replace('_', ' ')}",
                "duration": s.duration_seconds,
                "source": s.source,
                "metadata": s.metadata or {},
            })

        # Challenge attempts
        result = await self.db.execute(
            select(ChallengeAttempt).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.started_at >= start,
                ChallengeAttempt.started_at < end,
            ).order_by(ChallengeAttempt.started_at)
        )
        for a in result.scalars().all():
            events.append({
                "timestamp": a.started_at,
                "type": "challenge_started",
                "title": "Started challenge",
                "source": "flexor",
                "metadata": {"attempt_id": a.id},
            })
            if a.status == AttemptStatus.evaluated and a.evaluated_at:
                events.append({
                    "timestamp": a.evaluated_at,
                    "type": "challenge_completed",
                    "title": f"Completed challenge (score: {a.overall_score:.0f})",
                    "source": "flexor",
                    "metadata": {"score": a.overall_score},
                })

        return events

    def _format_event_title(self, event_type: str) -> str:
        titles = {
            "debugging_started": "Started debugging",
            "debugging_solved": "Solved independently",
            "ai_asked": "Asked AI",
            "ai_completed": "AI completed task",
            "refactor_started": "Refactoring",
            "focus_session": "Focus session",
            "context_switch": "Context switch",
            "deep_work": "Deep work session",
        }
        return titles.get(event_type, event_type.replace("_", " ").title())
