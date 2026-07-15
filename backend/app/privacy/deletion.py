"""Data Deleter — Right to be forgotten."""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from app.models.user import User
from app.models.challenge import ChallengeAttempt
from app.models.cognitive_profile import CognitiveProfile, CognitiveDimensionScore, SkillDecay, LearningPath, Prediction
from app.models.telemetry import TelemetryEvent, ActivitySession, ProductivitySignal
from app.models.user_memory import UserMemory
from app.models.conversation import Conversation, ConversationMessage
from app.models.notification import Notification
from app.models.gamification import UserAchievement, LeaderboardEntry
from app.models.stats import UserStats


class DataDeleter:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def delete_user_data(self, user_id: str, keep_account: bool = True) -> dict:
        deleted = {}

        # Delete telemetry
        result = await self.db.execute(delete(TelemetryEvent).where(TelemetryEvent.user_id == user_id))
        deleted["telemetry_events"] = result.rowcount

        result = await self.db.execute(delete(ActivitySession).where(ActivitySession.user_id == user_id))
        deleted["activity_sessions"] = result.rowcount

        result = await self.db.execute(delete(ProductivitySignal).where(ProductivitySignal.user_id == user_id))
        deleted["productivity_signals"] = result.rowcount

        # Delete cognitive data
        profile_result = await self.db.execute(select(CognitiveProfile).where(CognitiveProfile.user_id == user_id))
        profile = profile_result.scalar_one_or_none()
        if profile:
            await self.db.execute(delete(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id))
            await self.db.execute(delete(CognitiveProfile).where(CognitiveProfile.id == profile.id))
            deleted["cognitive_profile"] = 1

        result = await self.db.execute(delete(SkillDecay).where(SkillDecay.user_id == user_id))
        deleted["skill_decay"] = result.rowcount

        result = await self.db.execute(delete(LearningPath).where(LearningPath.user_id == user_id))
        deleted["learning_paths"] = result.rowcount

        result = await self.db.execute(delete(Prediction).where(Prediction.user_id == user_id))
        deleted["predictions"] = result.rowcount

        # Delete memory and conversations
        result = await self.db.execute(delete(UserMemory).where(UserMemory.user_id == user_id))
        deleted["memories"] = result.rowcount

        result = await self.db.execute(delete(Conversation).where(Conversation.user_id == user_id))
        deleted["conversations"] = result.rowcount

        # Delete gamification
        result = await self.db.execute(delete(UserAchievement).where(UserAchievement.user_id == user_id))
        deleted["achievements"] = result.rowcount

        result = await self.db.execute(delete(LeaderboardEntry).where(LeaderboardEntry.user_id == user_id))
        deleted["leaderboard_entries"] = result.rowcount

        result = await self.db.execute(delete(UserStats).where(UserStats.user_id == user_id))
        deleted["stats"] = result.rowcount

        result = await self.db.execute(delete(Notification).where(Notification.user_id == user_id))
        deleted["notifications"] = result.rowcount

        # Delete attempts
        result = await self.db.execute(delete(ChallengeAttempt).where(ChallengeAttempt.user_id == user_id))
        deleted["attempts"] = result.rowcount

        # Delete account if requested
        if not keep_account:
            result = await self.db.execute(delete(User).where(User.id == user_id))
            deleted["user"] = result.rowcount

        await self.db.flush()
        return deleted
