from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import async_session
from app.models.user import User
from app.tasks.notifications import create_daily_reminder, check_streak_warning, generate_weekly_report
from app.tasks.achievements import check_achievements


async def run_daily_tasks():
    async with async_session() as db:
        result = await db.execute(select(User.id))
        user_ids = [row[0] for row in result.all()]

    for user_id in user_ids:
        try:
            await create_daily_reminder(user_id)
            await check_streak_warning(user_id)
            await check_achievements(user_id)
        except Exception as e:
            print(f"Error in daily tasks for user {user_id}: {e}")


async def run_weekly_tasks():
    async with async_session() as db:
        result = await db.execute(select(User.id))
        user_ids = [row[0] for row in result.all()]

    for user_id in user_ids:
        try:
            await generate_weekly_report(user_id)
        except Exception as e:
            print(f"Error in weekly tasks for user {user_id}: {e}")
