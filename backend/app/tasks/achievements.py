from datetime import datetime, timezone

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import async_session
from app.models.user import User
from app.models.challenge import ChallengeAttempt, AttemptStatus, Challenge, ChallengeCategory
from app.models.gamification import UserAchievement, AchievementType
from app.models.notification import Notification, NotificationType


ACHIEVEMENT_DEFINITIONS = {
    "first_challenge": {"title": "First Step", "description": "Complete your first challenge", "icon": "🎯"},
    "streak_7": {"title": "7 Days Independent", "description": "Maintain a 7-day streak", "icon": "🔥"},
    "streak_30": {"title": "30 Day Warrior", "description": "Maintain a 30-day streak", "icon": "⚡"},
    "bug_fix_30": {"title": "Bug Hunter", "description": "Fix 30 bugs without AI", "icon": "🐛"},
    "writer_level_5": {"title": "Writer Level 5", "description": "Reach writing skill level 5", "icon": "✍️"},
    "critical_thinker": {"title": "Critical Thinker", "description": "Score 90+ on 10 critical thinking challenges", "icon": "🧠"},
    "deep_focus": {"title": "Deep Focus", "description": "Complete 5 challenges in a single session", "icon": "🎯"},
    "speed_demon": {"title": "Speed Demon", "description": "Complete a hard challenge in under 2 minutes", "icon": "⚡"},
    "perfectionist": {"title": "Perfectionist", "description": "Score 100 on any challenge", "icon": "💎"},
}


async def check_achievements(user_id: str):
    async with async_session() as db:
        result = await db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            return

        existing = await db.execute(
            select(UserAchievement.achievement_type).where(UserAchievement.user_id == user_id)
        )
        unlocked = {row[0] for row in existing.all()}

        new_achievements = []

        if "first_challenge" not in unlocked:
            attempts = await db.execute(
                select(func.count(ChallengeAttempt.id)).where(
                    ChallengeAttempt.user_id == user_id,
                    ChallengeAttempt.status == AttemptStatus.evaluated,
                )
            )
            if (attempts.scalar() or 0) >= 1:
                new_achievements.append("first_challenge")

        if "streak_7" not in unlocked and user.streak_days >= 7:
            new_achievements.append("streak_7")

        if "streak_30" not in unlocked and user.streak_days >= 30:
            new_achievements.append("streak_30")

        if "speed_demon" not in unlocked:
            hard_attempts = await db.execute(
                select(ChallengeAttempt).join(Challenge).where(
                    ChallengeAttempt.user_id == user_id,
                    ChallengeAttempt.status == AttemptStatus.evaluated,
                    Challenge.difficulty == "hard",
                    ChallengeAttempt.time_taken_seconds < 120,
                )
            )
            if hard_attempts.scalar_one_or_none():
                new_achievements.append("speed_demon")

        if "perfectionist" not in unlocked:
            perfect = await db.execute(
                select(ChallengeAttempt).where(
                    ChallengeAttempt.user_id == user_id,
                    ChallengeAttempt.status == AttemptStatus.evaluated,
                    ChallengeAttempt.overall_score >= 100,
                )
            )
            if perfect.scalar_one_or_none():
                new_achievements.append("perfectionist")

        if "critical_thinker" not in unlocked:
            critical_attempts = await db.execute(
                select(func.count(ChallengeAttempt.id)).join(Challenge).where(
                    ChallengeAttempt.user_id == user_id,
                    ChallengeAttempt.status == AttemptStatus.evaluated,
                    Challenge.category == ChallengeCategory.critical_thinking,
                    ChallengeAttempt.overall_score >= 90,
                )
            )
            if (critical_attempts.scalar() or 0) >= 10:
                new_achievements.append("critical_thinker")

        for achievement_type in new_achievements:
            if achievement_type in ACHIEVEMENT_DEFINITIONS:
                defn = ACHIEVEMENT_DEFINITIONS[achievement_type]
                achievement = UserAchievement(
                    user_id=user_id,
                    achievement_type=AchievementType(achievement_type),
                    title=defn["title"],
                    description=defn["description"],
                    icon_url=defn["icon"],
                )
                db.add(achievement)

                notification = Notification(
                    user_id=user_id,
                    type=NotificationType.achievement,
                    title=f"Achievement Unlocked: {defn['title']}",
                    body=defn["description"],
                )
                db.add(notification)

        if new_achievements:
            await db.commit()
