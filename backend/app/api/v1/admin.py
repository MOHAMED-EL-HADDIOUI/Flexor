from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.core.deps import get_current_user, get_admin_user
from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt
from app.models.gamification import AchievementType

router = APIRouter()


@router.get("/users")
async def admin_list_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user),
):
    result = await db.execute(select(User).offset(skip).limit(limit))
    users = result.scalars().all()
    total = await db.execute(select(func.count(User.id)))
    return {
        "users": [
            {
                "id": u.id,
                "email": u.email,
                "name": u.name,
                "level": u.level.value,
                "score": u.cognitive_score,
                "xp": u.xp,
                "streak_days": u.streak_days,
                "subscription_tier": u.subscription_tier.value,
                "created_at": u.created_at.isoformat(),
            }
            for u in users
        ],
        "total": total.scalar(),
    }


@router.get("/analytics")
async def admin_analytics(
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user),
):
    total_users = (await db.execute(select(func.count(User.id)))).scalar() or 0
    total_challenges = (await db.execute(select(func.count(Challenge.id)))).scalar() or 0
    total_attempts = (await db.execute(select(func.count(ChallengeAttempt.id)))).scalar() or 0
    avg_score = (await db.execute(select(func.coalesce(func.avg(ChallengeAttempt.overall_score), 0)))).scalar() or 0
    avg_dependence = (await db.execute(select(func.coalesce(func.avg(User.ai_dependence_score), 50)))).scalar() or 50

    return {
        "total_users": total_users,
        "total_challenges": total_challenges,
        "total_attempts": total_attempts,
        "average_score": round(float(avg_score), 1),
        "average_dependence": round(float(avg_dependence), 1),
    }
