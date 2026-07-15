"""Telemetry Collector — Ingest events from multiple sources."""
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.telemetry import TelemetryEvent, ActivitySession


class TelemetryCollector:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def ingest_event(self, user_id: str, source: str, event_type: str, duration_seconds: int | None = None, metadata: dict | None = None):
        event = TelemetryEvent(
            user_id=user_id,
            source=source,
            event_type=event_type,
            duration_seconds=duration_seconds,
            extra_data=metadata or {},
        )
        self.db.add(event)
        await self.db.flush()
        return event

    async def start_session(self, user_id: str, session_type: str, source: str, metadata: dict | None = None):
        session = ActivitySession(
            user_id=user_id,
            session_type=session_type,
            started_at=datetime.now(timezone.utc),
            source=source,
            extra_data=metadata or {},
        )
        self.db.add(session)
        await self.db.flush()
        return session

    async def end_session(self, session_id: str):
        result = await self.db.execute(select(ActivitySession).where(ActivitySession.id == session_id))
        session = result.scalar_one_or_none()
        if session:
            session.ended_at = datetime.now(timezone.utc)
            session.duration_seconds = int((session.ended_at - session.started_at).total_seconds())
            await self.db.flush()
        return session

    async def get_events(self, user_id: str, source: str | None = None, event_type: str | None = None, limit: int = 100):
        from sqlalchemy import select
        query = select(TelemetryEvent).where(TelemetryEvent.user_id == user_id)
        if source:
            query = query.where(TelemetryEvent.source == source)
        if event_type:
            query = query.where(TelemetryEvent.event_type == event_type)
        query = query.order_by(TelemetryEvent.timestamp.desc()).limit(limit)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def get_sessions(self, user_id: str, session_type: str | None = None, limit: int = 50):
        from sqlalchemy import select
        query = select(ActivitySession).where(ActivitySession.user_id == user_id)
        if session_type:
            query = query.where(ActivitySession.session_type == session_type)
        query = query.order_by(ActivitySession.started_at.desc()).limit(limit)
        result = await self.db.execute(query)
        return result.scalars().all()
