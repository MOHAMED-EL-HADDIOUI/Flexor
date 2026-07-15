"""Data Exporter — GDPR-compliant data export."""
import json
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.models.challenge import ChallengeAttempt
from app.models.cognitive_profile import CognitiveProfile, CognitiveDimensionScore
from app.models.telemetry import TelemetryEvent, ActivitySession, ProductivitySignal


class DataExporter:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def export_user_data(self, user_id: str) -> dict:
        user_result = await self.db.execute(select(User).where(User.id == user_id))
        user = user_result.scalar_one_or_none()

        attempts_result = await self.db.execute(select(ChallengeAttempt).where(ChallengeAttempt.user_id == user_id))
        attempts = attempts_result.scalars().all()

        profile_result = await self.db.execute(select(CognitiveProfile).where(CognitiveProfile.user_id == user_id))
        profile = profile_result.scalar_one_or_none()

        dims_result = await self.db.execute(select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id if profile else False))
        dims = dims_result.scalars().all() if profile else []

        telemetry_result = await self.db.execute(select(TelemetryEvent).where(TelemetryEvent.user_id == user_id))
        telemetry = telemetry_result.scalars().all()

        sessions_result = await self.db.execute(select(ActivitySession).where(ActivitySession.user_id == user_id))
        sessions = sessions_result.scalars().all()

        return {
            "export_date": datetime.now(timezone.utc).isoformat(),
            "user": {
                "id": user.id if user else None,
                "email": user.email if user else None,
                "name": user.name if user else None,
                "created_at": user.created_at.isoformat() if user else None,
            },
            "challenges": [{"id": a.id, "challenge_id": a.challenge_id, "score": a.overall_score, "date": a.evaluated_at.isoformat() if a.evaluated_at else None} for a in attempts],
            "cognitive_profile": {
                "overall_score": profile.overall_score if profile else None,
                "dimensions": [{"dimension": d.dimension.value, "score": d.score, "trend": d.trend.value} for d in dims],
            } if profile else None,
            "telemetry": [{"type": e.event_type, "timestamp": e.timestamp.isoformat(), "source": e.source} for e in telemetry],
            "sessions": [{"type": s.session_type, "started": s.started_at.isoformat(), "duration": s.duration_seconds} for s in sessions],
        }

    async def export_json(self, user_id: str) -> str:
        data = await self.export_user_data(user_id)
        return json.dumps(data, indent=2, default=str)
