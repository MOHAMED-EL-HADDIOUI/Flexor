from datetime import datetime, timezone, timedelta

from sqlalchemy import select, and_, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import async_session
from app.models.user import User
from app.models.challenge import ChallengeAttempt, AttemptStatus
from app.models.notification import Notification, NotificationType
from app.models.stats import UserStats


async def create_daily_reminder(user_id: str):
    async with async_session() as db:
        result = await db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            return

        today = datetime.now(timezone.utc).date()
        today_start = datetime.combine(today, datetime.min.time()).replace(tzinfo=timezone.utc)
        today_end = today_start + timedelta(days=1)

        attempts_today = await db.execute(
            select(func.count(ChallengeAttempt.id)).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
                ChallengeAttempt.evaluated_at >= today_start,
                ChallengeAttempt.evaluated_at < today_end,
            )
        )
        count = attempts_today.scalar() or 0

        if count == 0:
            notification = Notification(
                user_id=user_id,
                type=NotificationType.reminder,
                title="Don't forget your daily reps!",
                body="You haven't completed any challenges today. Keep your streak going!",
            )
            db.add(notification)
            await db.commit()


async def check_streak_warning(user_id: str):
    async with async_session() as db:
        result = await db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user or user.streak_days < 3:
            return

        yesterday = (datetime.now(timezone.utc) - timedelta(days=1)).date()
        yesterday_start = datetime.combine(yesterday, datetime.min.time()).replace(tzinfo=timezone.utc)
        yesterday_end = yesterday_start + timedelta(days=1)

        yesterday_attempts = await db.execute(
            select(func.count(ChallengeAttempt.id)).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
                ChallengeAttempt.evaluated_at >= yesterday_start,
                ChallengeAttempt.evaluated_at < yesterday_end,
            )
        )
        count = yesterday_attempts.scalar() or 0

        if count == 0 and user.streak_days >= 3:
            notification = Notification(
                user_id=user_id,
                type=NotificationType.streak,
                title=f"Your {user.streak_days}-day streak is at risk!",
                body="Complete a challenge today to keep your streak alive!",
            )
            db.add(notification)
            await db.commit()


async def generate_weekly_report(user_id: str):
    async with async_session() as db:
        now = datetime.now(timezone.utc)
        week_start = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)

        result = await db.execute(
            select(
                func.count(ChallengeAttempt.id),
                func.coalesce(func.avg(ChallengeAttempt.overall_score), 0),
            ).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
                ChallengeAttempt.evaluated_at >= week_start,
            )
        )
        row = result.one()

        notification = Notification(
            user_id=user_id,
            type=NotificationType.report,
            title="Weekly Report Ready",
            body=f"You completed {row[0]} challenges this week with an average score of {row[1]:.1f}.",
        )
        db.add(notification)
        await db.commit()
