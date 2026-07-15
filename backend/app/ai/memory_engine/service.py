"""Memory Engine - Long-term user memory for learning preferences, mistakes, strengths, weaknesses."""
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.cognitive_profile import CognitiveDimensionScore
from app.models.challenge import Challenge, ChallengeAttempt


class UserMemory:
    pass


async def store_memory(db: AsyncSession, user_id: str, category: str, key: str, value: str, confidence: float = 0.8):
    from app.models.cognitive_profile import CognitiveProfile
    profile_result = await db.execute(select(CognitiveProfile).where(CognitiveProfile.user_id == user_id))
    profile = profile_result.scalar_one_or_none()
    if not profile:
        return None
    existing = await db.execute(
        select(UserMemory).where(UserMemory.user_id == user_id, UserMemory.category == category, UserMemory.key == key)
    )
    mem = existing.scalar_one_or_none()
    if mem:
        mem.value = value
        mem.confidence = confidence
        mem.last_referenced = datetime.now(timezone.utc)
        mem.updated_at = datetime.now(timezone.utc)
    else:
        mem = UserMemory(user_id=user_id, category=category, key=key, value=value, confidence=confidence)
        db.add(mem)
    await db.flush()
    return mem


async def recall_memories(db: AsyncSession, user_id: str, category: str | None = None, limit: int = 20) -> list[dict]:
    query = select(UserMemory).where(UserMemory.user_id == user_id)
    if category:
        query = query.where(UserMemory.category == category)
    query = query.order_by(UserMemory.confidence.desc(), UserMemory.updated_at.desc()).limit(limit)
    result = await db.execute(query)
    memories = result.scalars().all()
    return [{"category": m.category, "key": m.key, "value": m.value, "confidence": m.confidence} for m in memories]


async def extract_memories_from_attempt(db: AsyncSession, user_id: str, attempt: ChallengeAttempt):
    if not attempt.overall_score:
        return
    ch_result = await db.execute(select(Challenge).where(Challenge.id == attempt.challenge_id))
    challenge = ch_result.scalar_one_or_none()
    if not challenge:
        return
    category = challenge.category.value
    score = attempt.overall_score

    if score >= 85:
        await store_memory(db, user_id, "strength", f"{category}_mastery", f"High proficiency in {category} (score: {score:.0f})", 0.9)
    elif score < 50:
        await store_memory(db, user_id, "weakness", f"{category}_needs_work", f"Struggles with {category} (score: {score:.0f})", 0.85)

    if attempt.used_ai_hint:
        await store_memory(db, user_id, "mistake", f"{category}_hint_used", f"Needed AI hint for {category}", 0.7)
    else:
        await store_memory(db, user_id, "strength", f"{category}_independent", f"Completed {category} independently", 0.8)

    if attempt.time_taken_seconds and challenge.time_limit_seconds:
        ratio = attempt.time_taken_seconds / challenge.time_limit_seconds
        if ratio < 0.3:
            await store_memory(db, user_id, "strength", f"{category}_speed", f"Fast completion of {category}", 0.75)
        elif ratio > 0.9:
            await store_memory(db, user_id, "preference", f"{category}_needs_time", f"Needs more time for {category} challenges", 0.6)
