"""Telemetry Analyzer — Derive productivity signals from events."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.telemetry import TelemetryEvent, ActivitySession, ProductivitySignal


class TelemetryAnalyzer:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def analyze_daily(self, user_id: str, date: datetime | None = None):
        if date is None:
            date = datetime.now(timezone.utc).date()
        day_start = datetime.combine(date, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)

        events = await self._get_events_in_range(user_id, day_start, day_end)
        sessions = await self._get_sessions_in_range(user_id, day_start, day_end)

        signals = []

        # Detect deep work sessions (>= 25 min uninterrupted)
        deep_work = self._detect_deep_work(sessions)
        if deep_work:
            signals.append({"type": "deep_work", "value": len(deep_work), "duration": sum(d["duration"] for d in deep_work)})

        # Detect context switches
        switches = self._detect_context_switches(events)
        if switches:
            signals.append({"type": "context_switch", "value": len(switches)})

        # Detect focus sessions
        focus = self._detect_focus(sessions)
        if focus:
            signals.append({"type": "focus", "value": len(focus), "duration": sum(d["duration"] for d in focus)})

        # Detect coding sessions
        coding = [s for s in sessions if s.session_type == "coding"]
        if coding:
            signals.append({"type": "coding", "value": len(coding), "duration": sum(s.duration_seconds or 0 for s in coding)})

        # Detect AI usage
        ai_events = [e for e in events if "ai" in e.event_type.lower()]
        if ai_events:
            signals.append({"type": "ai_usage", "value": len(ai_events)})

        # Store signals
        for sig in signals:
            signal = ProductivitySignal(
                user_id=user_id,
                signal_type=sig["type"],
                value=sig.get("value", 0),
                duration_seconds=sig.get("duration"),
                extra_data=sig,
            )
            self.db.add(signal)
        await self.db.flush()

        return signals

    async def get_daily_summary(self, user_id: str, date: datetime | None = None):
        if date is None:
            date = datetime.now(timezone.utc).date()

        signals = await self._get_signals_for_date(user_id, date)
        sessions = await self._get_sessions_for_date(user_id, date)

        return {
            "date": date.isoformat(),
            "signals": [{"type": s.signal_type, "value": s.value, "duration": s.duration_seconds} for s in signals],
            "sessions": len(sessions),
            "total_active_time": sum(s.duration_seconds or 0 for s in sessions),
        }

    async def get_weekly_summary(self, user_id: str):
        now = datetime.now(timezone.utc)
        week_start = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)

        result = await self.db.execute(
            select(ProductivitySignal).where(
                ProductivitySignal.user_id == user_id,
                ProductivitySignal.timestamp >= week_start,
            )
        )
        signals = result.scalars().all()

        summary = {}
        for sig in signals:
            if sig.signal_type not in summary:
                summary[sig.signal_type] = {"count": 0, "total_duration": 0}
            summary[sig.signal_type]["count"] += 1
            summary[sig.signal_type]["total_duration"] += sig.duration_seconds or 0

        return {"week_start": week_start.date().isoformat(), "signals": summary}

    def _detect_deep_work(self, sessions):
        deep_work = []
        for s in sessions:
            if s.duration_seconds and s.duration_seconds >= 1500:  # 25 minutes
                deep_work.append({"session_id": s.id, "duration": s.duration_seconds})
        return deep_work

    def _detect_context_switches(self, events):
        switches = []
        sorted_events = sorted(events, key=lambda e: e.timestamp)
        for i in range(1, len(sorted_events)):
            if sorted_events[i].event_type != sorted_events[i-1].event_type:
                switches.append({"from": sorted_events[i-1].event_type, "to": sorted_events[i].event_type})
        return switches

    def _detect_focus(self, sessions):
        focus = []
        for s in sessions:
            if s.duration_seconds and s.duration_seconds >= 600:  # 10 minutes
                focus.append({"session_id": s.id, "duration": s.duration_seconds})
        return focus

    async def _get_events_in_range(self, user_id, start, end):
        result = await self.db.execute(
            select(TelemetryEvent).where(
                TelemetryEvent.user_id == user_id,
                TelemetryEvent.timestamp >= start,
                TelemetryEvent.timestamp < end,
            )
        )
        return result.scalars().all()

    async def _get_sessions_in_range(self, user_id, start, end):
        result = await self.db.execute(
            select(ActivitySession).where(
                ActivitySession.user_id == user_id,
                ActivitySession.started_at >= start,
                ActivitySession.started_at < end,
            )
        )
        return result.scalars().all()

    async def _get_signals_for_date(self, user_id, date):
        day_start = datetime.combine(date, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)
        result = await self.db.execute(
            select(ProductivitySignal).where(
                ProductivitySignal.user_id == user_id,
                ProductivitySignal.timestamp >= day_start,
                ProductivitySignal.timestamp < day_end,
            )
        )
        return result.scalars().all()

    async def _get_sessions_for_date(self, user_id, date):
        day_start = datetime.combine(date, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)
        result = await self.db.execute(
            select(ActivitySession).where(
                ActivitySession.user_id == user_id,
                ActivitySession.started_at >= day_start,
                ActivitySession.started_at < day_end,
            )
        )
        return result.scalars().all()
