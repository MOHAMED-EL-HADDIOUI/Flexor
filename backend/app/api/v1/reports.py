from datetime import datetime, timezone, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.models.challenge import ChallengeAttempt, AttemptStatus
from app.schemas.dashboard import TrendPoint

router = APIRouter()


@router.get("/weekly")
async def weekly_report(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    now = datetime.now(timezone.utc)
    week_start = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)

    result = await db.execute(
        select(
            func.count(ChallengeAttempt.id),
            func.coalesce(func.avg(ChallengeAttempt.overall_score), 0),
            func.coalesce(func.sum(ChallengeAttempt.time_taken_seconds), 0),
        ).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= week_start,
        )
    )
    row = result.one()

    independent = await db.execute(
        select(func.count(ChallengeAttempt.id)).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.used_ai_hint == False,
            ChallengeAttempt.evaluated_at >= week_start,
        )
    )
    independent_count = independent.scalar() or 0

    return {
        "period_start": week_start.isoformat(),
        "period_end": now.isoformat(),
        "challenges_completed": row[0],
        "average_score": round(float(row[1]), 1),
        "total_time_seconds": row[2],
        "independent_wins": independent_count,
        "independence_rate": round(independent_count / max(row[0], 1) * 100, 1),
    }


@router.get("/monthly")
async def monthly_report(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    now = datetime.now(timezone.utc)
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

    result = await db.execute(
        select(
            func.count(ChallengeAttempt.id),
            func.coalesce(func.avg(ChallengeAttempt.overall_score), 0),
            func.coalesce(func.sum(ChallengeAttempt.time_taken_seconds), 0),
        ).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= month_start,
        )
    )
    row = result.one()

    independent = await db.execute(
        select(func.count(ChallengeAttempt.id)).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.used_ai_hint == False,
            ChallengeAttempt.evaluated_at >= month_start,
        )
    )
    independent_count = independent.scalar() or 0

    return {
        "period_start": month_start.isoformat(),
        "period_end": now.isoformat(),
        "challenges_completed": row[0],
        "average_score": round(float(row[1]), 1),
        "total_time_seconds": row[2],
        "independent_wins": independent_count,
        "independence_rate": round(independent_count / max(row[0], 1) * 100, 1),
        "cognitive_score": user.cognitive_score,
        "level": user.level.value,
    }
