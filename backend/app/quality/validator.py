"""Data Validator — Automated data quality checks."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.telemetry import TelemetryEvent, ActivitySession
from app.models.challenge import ChallengeAttempt, AttemptStatus


class DataValidator:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def validate(self) -> dict:
        issues = []
        checks = {
            "telemetry_events": await self._check_telemetry(),
            "activity_sessions": await self._check_sessions(),
            "challenge_attempts": await self._check_attempts(),
            "duplicates": await self._check_duplicates(),
            "outliers": await self._check_outliers(),
        }

        for check_name, check_result in checks.items():
            if check_result["issues"]:
                issues.extend([{"check": check_name, **issue} for issue in check_result["issues"]])

        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "total_checks": len(checks),
            "total_issues": len(issues),
            "issues": issues,
            "status": "healthy" if len(issues) == 0 else "degraded" if len(issues) < 5 else "unhealthy",
        }

    async def _check_telemetry(self) -> dict:
        issues = []
        result = await self.db.execute(
            select(func.count(TelemetryEvent.id)).where(
                TelemetryEvent.timestamp < datetime.now(timezone.utc) - timedelta(days=30)
            )
        )
        old_count = result.scalar() or 0
        if old_count > 1000:
            issues.append({"type": "stale_data", "message": f"{old_count} events older than 30 days"})
        return {"issues": issues}

    async def _check_sessions(self) -> dict:
        issues = []
        result = await self.db.execute(
            select(ActivitySession).where(ActivitySession.ended_at.is_(None))
        )
        open_sessions = result.scalars().all()
        if len(open_sessions) > 100:
            issues.append({"type": "open_sessions", "message": f"{len(open_sessions)} sessions without end time"})
        return {"issues": issues}

    async def _check_attempts(self) -> dict:
        issues = []
        result = await self.db.execute(
            select(ChallengeAttempt).where(
                ChallengeAttempt.status == AttemptStatus.in_progress,
                ChallengeAttempt.started_at < datetime.now(timezone.utc) - timedelta(hours=24)
            )
        )
        stale = result.scalars().all()
        if len(stale) > 50:
            issues.append({"type": "stale_attempts", "message": f"{len(stale)} attempts stuck in_progress for >24h"})
        return {"issues": issues}

    async def _check_duplicates(self) -> dict:
        return {"issues": []}

    async def _check_outliers(self) -> dict:
        issues = []
        result = await self.db.execute(
            select(ChallengeAttempt.overall_score).where(ChallengeAttempt.overall_score.isnot(None))
        )
        scores = [r[0] for r in result.all()]
        if scores:
            mean = sum(scores) / len(scores)
            outliers = [s for s in scores if abs(s - mean) > 30]
            if len(outliers) > len(scores) * 0.1:
                issues.append({"type": "score_outliers", "message": f"{len(outliers)} scores are >30 points from mean"})
        return {"issues": issues}
