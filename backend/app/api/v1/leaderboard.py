from datetime import datetime, timezone, timedelta

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.models.challenge import ChallengeAttempt, AttemptStatus
from app.schemas.gamification import LeaderboardResponse, LeaderboardEntry

router = APIRouter()


@router.get("", response_model=LeaderboardResponse)
async def global_leaderboard(
    period: str = Query("weekly", pattern="^(daily|weekly|monthly|all_time)$"),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    now = datetime.now(timezone.utc)

    if period == "daily":
        period_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    elif period == "weekly":
        period_start = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
    elif period == "monthly":
        period_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    else:
        period_start = datetime.min.replace(tzinfo=timezone.utc)

    if period == "all_time":
        result = await db.execute(
            select(User.id, User.name, User.avatar_url, User.cognitive_score, User.level)
            .order_by(User.cognitive_score.desc())
            .limit(100)
        )
    else:
        result = await db.execute(
            select(
                User.id,
                User.name,
                User.avatar_url,
                func.coalesce(func.avg(ChallengeAttempt.overall_score), 0).label("score"),
                User.level,
            )
            .join(ChallengeAttempt, ChallengeAttempt.user_id == User.id)
            .where(
                ChallengeAttempt.status == "evaluated",
                ChallengeAttempt.evaluated_at >= period_start,
            )
            .group_by(User.id, User.name, User.avatar_url, User.level)
            .order_by(func.avg(ChallengeAttempt.overall_score).desc())
            .limit(100)
        )

    entries = []
    user_rank = None
    for rank, row in enumerate(result.all(), 1):
        entry = LeaderboardEntry(
            rank=rank,
            user_id=row[0],
            user_name=row[1],
            user_avatar=row[2],
            score=round(row[3], 1) if isinstance(row[3], float) else round(float(row[3]), 1),
            level=row[4].value if hasattr(row[4], "value") else row[4],
        )
        entries.append(entry)
        if row[0] == user.id:
            user_rank = rank

    return LeaderboardResponse(period=period, entries=entries, user_rank=user_rank)
