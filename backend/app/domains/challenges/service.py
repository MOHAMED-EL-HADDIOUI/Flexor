"""Challenge Domain — Business logic for challenges and attempts."""
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus
from app.ai.evaluation_engine import evaluate_answer_ai
from app.services.scoring import update_user_scores
from app.ai.cognitive_profile import update_profile_after_attempt
from app.core.events import event_bus, EventType


class ChallengeService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_challenges(self, category: str | None = None, difficulty: str | None = None, skip: int = 0, limit: int = 20):
        query = select(Challenge).where(Challenge.is_active == True)
        if category:
            query = query.where(Challenge.category == category)
        if difficulty:
            query = query.where(Challenge.difficulty == difficulty)
        query = query.offset(skip).limit(limit)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def get_challenge(self, challenge_id: str) -> Challenge | None:
        result = await self.db.execute(select(Challenge).where(Challenge.id == challenge_id))
        return result.scalar_one_or_none()

    async def start_challenge(self, challenge_id: str, user_id: str) -> ChallengeAttempt:
        challenge = await self.get_challenge(challenge_id)
        if not challenge:
            raise ValueError("Challenge not found")

        existing = await self.db.execute(
            select(ChallengeAttempt).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.challenge_id == challenge_id,
                ChallengeAttempt.status == AttemptStatus.in_progress,
            )
        )
        if existing.scalar_one_or_none():
            raise ValueError("Challenge already in progress")

        attempt = ChallengeAttempt(user_id=user_id, challenge_id=challenge_id)
        self.db.add(attempt)
        await self.db.flush()

        await event_bus.publish(EventType.CHALLENGE_STARTED, {
            "user_id": user_id,
            "challenge_id": challenge_id,
            "attempt_id": attempt.id,
        })

        return attempt

    async def submit_attempt(self, attempt_id: str, user_id: str, answer: str) -> ChallengeAttempt:
        result = await self.db.execute(
            select(ChallengeAttempt).where(
                ChallengeAttempt.id == attempt_id, ChallengeAttempt.user_id == user_id
            )
        )
        attempt = result.scalar_one_or_none()
        if not attempt:
            raise ValueError("Attempt not found")
        if attempt.status != AttemptStatus.in_progress:
            raise ValueError("Attempt already submitted")

        challenge_result = await self.db.execute(select(Challenge).where(Challenge.id == attempt.challenge_id))
        challenge = challenge_result.scalar_one_or_none()

        time_taken = int((datetime.now(timezone.utc) - attempt.started_at).total_seconds())

        evaluation = await evaluate_answer_ai(
            db=self.db, answer=answer, challenge=challenge,
            time_taken=time_taken, time_limit=challenge.time_limit_seconds,
        )

        attempt.answer = answer
        attempt.time_taken_seconds = time_taken
        attempt.accuracy_score = evaluation["accuracy_score"]
        attempt.originality_score = evaluation["originality_score"]
        attempt.reasoning_score = evaluation["reasoning_score"]
        attempt.speed_score = evaluation["speed_score"]
        attempt.confidence_score = evaluation["confidence_score"]
        attempt.overall_score = evaluation["overall_score"]
        attempt.ai_evaluation = evaluation
        attempt.status = AttemptStatus.evaluated
        attempt.submitted_at = datetime.now(timezone.utc)
        attempt.evaluated_at = datetime.now(timezone.utc)

        user_result = await self.db.execute(select("User").where("User.id" == user_id))
        from app.models.user import User
        user_result = await self.db.execute(select(User).where(User.id == user_id))
        user = user_result.scalar_one_or_none()
        if user:
            await update_user_scores(self.db, user, attempt)

        await update_profile_after_attempt(self.db, user_id, attempt)

        await event_bus.publish(EventType.CHALLENGE_EVALUATED, {
            "user_id": user_id,
            "challenge_id": attempt.challenge_id,
            "attempt_id": attempt.id,
            "overall_score": attempt.overall_score,
            "category": challenge.category.value if challenge else "unknown",
            "difficulty": challenge.difficulty.value if challenge else "unknown",
        })

        return attempt
