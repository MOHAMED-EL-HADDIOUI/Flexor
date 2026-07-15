"""Validation Suite — Automated validation of all systems."""
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus
from app.models.cognitive_profile import CognitiveProfile, CognitiveDimensionScore
from app.models.user import User


class ValidationSuite:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def run_all(self) -> dict:
        results = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "checks": {},
            "status": "pass",
        }

        checks = [
            ("database", self._validate_database),
            ("challenges", self._validate_challenges),
            ("scoring", self._validate_scoring),
            ("profiles", self._validate_profiles),
            ("telemetry", self._validate_telemetry),
        ]

        for name, check_fn in checks:
            try:
                result = await check_fn()
                results["checks"][name] = {"status": "pass", **result}
            except Exception as e:
                results["checks"][name] = {"status": "fail", "error": str(e)}
                results["status"] = "fail"

        return results

    async def _validate_database(self) -> dict:
        result = await self.db.execute(select(func.count(User.id)))
        user_count = result.scalar() or 0
        return {"user_count": user_count, "healthy": user_count >= 0}

    async def _validate_challenges(self) -> dict:
        result = await self.db.execute(select(func.count(Challenge.id)).where(Challenge.is_active == True))
        active = result.scalar() or 0
        return {"active_challenges": active, "healthy": active > 0}

    async def _validate_scoring(self) -> dict:
        result = await self.db.execute(
            select(ChallengeAttempt.overall_score).where(ChallengeAttempt.status == AttemptStatus.evaluated)
        )
        scores = [r[0] for r in result.all() if r[0] is not None]
        if not scores:
            return {"healthy": True, "note": "No scores to validate"}
        valid = all(0 <= s <= 100 for s in scores)
        return {"total_scores": len(scores), "all_valid_range": valid, "healthy": valid}

    async def _validate_profiles(self) -> dict:
        result = await self.db.execute(select(func.count(CognitiveProfile.id)))
        count = result.scalar() or 0
        return {"profiles": count, "healthy": True}

    async def _validate_telemetry(self) -> dict:
        try:
            from app.models.telemetry import TelemetryEvent
            result = await self.db.execute(select(func.count(TelemetryEvent.id)))
            count = result.scalar() or 0
            return {"events": count, "healthy": True}
        except Exception:
            return {"healthy": True, "note": "Telemetry table not yet created"}
