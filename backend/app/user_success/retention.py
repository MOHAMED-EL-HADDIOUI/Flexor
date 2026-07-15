"""Retention Tracker — Track user retention and engagement."""
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Any


class RetentionTracker:
    def __init__(self):
        self._user_activity: dict[str, list[datetime]] = {}

    def record_activity(self, user_id: str):
        if user_id not in self._user_activity:
            self._user_activity[user_id] = []
        self._user_activity[user_id].append(datetime.now(timezone.utc))

    async def get_retention(self, user_id: str, days: int = 30) -> dict:
        activities = self._user_activity.get(user_id, [])
        cutoff = datetime.now(timezone.utc) - timedelta(days=days)
        active_days = set(a.date() for a in activities if a >= cutoff)

        total_days = days
        active_count = len(active_days)
        retention_rate = (active_count / max(total_days, 1)) * 100

        return {
            "retention_rate": round(retention_rate, 1),
            "active_days": active_count,
            "total_days": total_days,
            "last_active": activities[-1].isoformat() if activities else None,
        }

    async def get_engagement_score(self, user_id: str) -> dict:
        activities = self._user_activity.get(user_id, [])
        recent = [a for a in activities if a >= datetime.now(timezone.utc) - timedelta(days=7)]
        engagement = min(100, len(recent) * 15)
        return {"engagement_score": engagement, "recent_activities": len(recent)}

    def get_all_user_stats(self) -> dict:
        stats = {}
        for user_id, activities in self._user_activity.items():
            recent = [a for a in activities if a >= datetime.now(timezone.utc) - timedelta(days=30)]
            stats[user_id] = {"total_activities": len(activities), "recent_30d": len(recent)}
        return stats
