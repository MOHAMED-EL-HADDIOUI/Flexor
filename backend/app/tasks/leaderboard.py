from datetime import datetime, timezone, timedelta

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import async_session
from app.models.user import User
from app.models.challenge import ChallengeAttempt, AttemptStatus
from app.models.gamification import LeaderboardEntry, LeaderboardPeriod


async def update_leaderboards():
    async with async_session() as db:
        now = datetime.now(timezone.utc)

        periods = {
            "daily": now.replace(hour=0, minute=0, second=0, microsecond=0),
            "weekly": (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0),
            "monthly": now.replace(day=1, hour=0, minute=0, second=0, microsecond=0),
            "all_time": datetime.min.replace(tzinfo=timezone.utc),
        }

        for period_name, period_start in periods.items():
            existing = await db.execute(
                select(LeaderboardEntry).where(
                    LeaderboardEntry.period == LeaderboardPeriod(period_name),
                    LeaderboardEntry.period_start == period_start,
                )
            )
            for entry in existing.scalars().all():
                await db.delete(entry)

            if period_name == "all_time":
                result = await db.execute(
                    select(User.id, User.cognitive_score)
                    .order_by(User.cognitive_score.desc())
                    .limit(100)
                )
            else:
                result = await db.execute(
                    select(
                        ChallengeAttempt.user_id,
                        func.coalesce(func.avg(ChallengeAttempt.overall_score), 0).label("score"),
                    )
                    .where(
                        ChallengeAttempt.status == AttemptStatus.evaluated,
                        ChallengeAttempt.evaluated_at >= period_start,
                    )
                    .group_by(ChallengeAttempt.user_id)
                    .order_by(func.avg(ChallengeAttempt.overall_score).desc())
                    .limit(100)
                )

            for rank, row in enumerate(result.all(), 1):
                entry = LeaderboardEntry(
                    user_id=row[0],
                    period=LeaderboardPeriod(period_name),
                    period_start=period_start,
                    score=float(row[1]),
                    rank=rank,
                )
                db.add(entry)

        await db.commit()
        print("Leaderboards updated successfully")
