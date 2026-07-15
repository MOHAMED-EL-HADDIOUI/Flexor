from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.models.gamification import UserAchievement, AchievementType
from app.schemas.gamification import AchievementResponse, AchievementDefinition

router = APIRouter()

ACHIEVEMENT_DEFINITIONS: list[AchievementDefinition] = [
    AchievementDefinition(type="first_challenge", title="First Step", description="Complete your first challenge", icon="🎯", requirement="Complete 1 challenge"),
    AchievementDefinition(type="streak_7", title="7 Days Independent", description="Maintain a 7-day streak", icon="🔥", requirement="7-day streak"),
    AchievementDefinition(type="streak_30", title="30 Day Warrior", description="Maintain a 30-day streak", icon="⚡", requirement="30-day streak"),
    AchievementDefinition(type="bug_fix_30", title="Bug Hunter", description="Fix 30 bugs without AI", icon="🐛", requirement="30 bug fixes without AI"),
    AchievementDefinition(type="writer_level_5", title="Writer Level 5", description="Reach writing skill level 5", icon="✍️", requirement="Writing skill level 5"),
    AchievementDefinition(type="critical_thinker", title="Critical Thinker", description="Score 90+ on 10 critical thinking challenges", icon="🧠", requirement="10 critical thinking challenges at 90+"),
    AchievementDefinition(type="deep_focus", title="Deep Focus", description="Complete 5 challenges in a single session", icon="🎯", requirement="5 challenges in one session"),
    AchievementDefinition(type="no_ai_friday", title="No AI Friday", description="Complete all Friday challenges without AI hints", icon="🚫", requirement="No AI hints on Friday"),
    AchievementDefinition(type="speed_demon", title="Speed Demon", description="Complete a hard challenge in under 2 minutes", icon="⚡", requirement="Hard challenge in <2min"),
    AchievementDefinition(type="perfectionist", title="Perfectionist", description="Score 100 on any challenge", icon="💎", requirement="Score 100 on any challenge"),
]


@router.get("", response_model=list[AchievementResponse])
async def list_achievements(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(UserAchievement).where(UserAchievement.user_id == user.id)
    )
    return result.scalars().all()


@router.get("/available", response_model=list[AchievementDefinition])
async def available_achievements(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(UserAchievement.achievement_type).where(UserAchievement.user_id == user.id)
    )
    unlocked = {row[0] for row in result.all()}

    return [a for a in ACHIEVEMENT_DEFINITIONS if a.type not in unlocked]
