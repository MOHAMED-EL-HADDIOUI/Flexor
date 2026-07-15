from celery import Celery
from celery.schedules import crontab

from app.core.config import get_settings

settings = get_settings()

celery_app = Celery(
    "flexor",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=300,
    task_soft_time_limit=240,
    broker_connection_retry_on_startup=True,
)

celery_app.conf.beat_schedule = {
    "daily-tasks": {
        "task": "app.tasks.celery_app.run_daily",
        "schedule": crontab(hour=0, minute=0),
    },
    "weekly-tasks": {
        "task": "app.tasks.celery_app.run_weekly",
        "schedule": crontab(hour=0, minute=0, day_of_week=0),
    },
    "update-leaderboards": {
        "task": "app.tasks.celery_app.update_leaderboards",
        "schedule": crontab(hour=1, minute=0),
    },
}


@celery_app.task(name="app.tasks.celery_app.run_daily")
def run_daily():
    import asyncio
    from app.tasks.daily import run_daily_tasks
    asyncio.run(run_daily_tasks())


@celery_app.task(name="app.tasks.celery_app.run_weekly")
def run_weekly():
    import asyncio
    from app.tasks.daily import run_weekly_tasks
    asyncio.run(run_weekly_tasks())


@celery_app.task(name="app.tasks.celery_app.update_leaderboards")
def update_leaderboards():
    import asyncio
    from app.tasks.leaderboard import update_leaderboards
    asyncio.run(update_leaderboards())
