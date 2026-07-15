"""Cognitive Profile Engine - Continuously evolving user cognitive profiles."""
import math
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt, ChallengeCategory
from app.models.cognitive_profile import (
    CognitiveProfile, CognitiveDimensionScore, CognitiveDimension, TrendDirection
)

CATEGORY_DIMENSION_MAP = {
    ChallengeCategory.critical_thinking: [CognitiveDimension.critical_thinking, CognitiveDimension.logical_reasoning],
    ChallengeCategory.decision: [CognitiveDimension.decision_making, CognitiveDimension.logical_reasoning],
    ChallengeCategory.coding: [CognitiveDimension.coding, CognitiveDimension.logical_reasoning],
    ChallengeCategory.bug_fixing: [CognitiveDimension.coding, CognitiveDimension.logical_reasoning, CognitiveDimension.critical_thinking],
    ChallengeCategory.writing: [CognitiveDimension.writing, CognitiveDimension.communication],
    ChallengeCategory.communication: [CognitiveDimension.communication, CognitiveDimension.writing],
    ChallengeCategory.memory: [CognitiveDimension.memory, CognitiveDimension.focus],
    ChallengeCategory.math: [CognitiveDimension.logical_reasoning, CognitiveDimension.mathematics],
    ChallengeCategory.system_design: [CognitiveDimension.systems_thinking, CognitiveDimension.critical_thinking],
    ChallengeCategory.product_design: [CognitiveDimension.creativity, CognitiveDimension.decision_making],
    ChallengeCategory.presentation: [CognitiveDimension.communication, CognitiveDimension.creativity],
    ChallengeCategory.interview: [CognitiveDimension.communication, CognitiveDimension.critical_thinking, CognitiveDimension.confidence],
}

DIFFICULTY_WEIGHTS = {"easy": 0.7, "medium": 1.0, "hard": 1.3, "expert": 1.6}
LEARNING_RATE = 0.15
MIN_CONFIDENCE = 10.0
MAX_CONFIDENCE = 95.0


async def get_or_create_profile(db: AsyncSession, user_id: str) -> CognitiveProfile:
    result = await db.execute(select(CognitiveProfile).where(CognitiveProfile.user_id == user_id))
    profile = result.scalar_one_or_none()
    if not profile:
        profile = CognitiveProfile(user_id=user_id)
        db.add(profile)
        await db.flush()
        for dim in CognitiveDimension:
            db.add(CognitiveDimensionScore(profile_id=profile.id, dimension=dim, score=50.0, confidence_interval=25.0))
        await db.flush()
    return profile


async def update_profile_after_attempt(db: AsyncSession, user_id: str, attempt: ChallengeAttempt):
    profile = await get_or_create_profile(db, user_id)
    challenge_result = await db.execute(select(Challenge).where(Challenge.id == attempt.challenge_id))
    challenge = challenge_result.scalar_one_or_none()
    if not challenge:
        return

    dimensions = CATEGORY_DIMENSION_MAP.get(challenge.category, [CognitiveDimension.logical_reasoning])
    diff_weight = DIFFICULTY_WEIGHTS.get(challenge.difficulty, 1.0)

    for dim in dimensions:
        result = await db.execute(
            select(CognitiveDimensionScore).where(
                CognitiveDimensionScore.profile_id == profile.id,
                CognitiveDimensionScore.dimension == dim,
            )
        )
        dim_score = result.scalar_one_or_none()
        if not dim_score:
            dim_score = CognitiveDimensionScore(profile_id=profile.id, dimension=dim, score=50.0, confidence_interval=25.0)
            db.add(dim_score)
            await db.flush()

        attempt_score = attempt.overall_score or 50.0
        old_score = dim_score.score
        score_delta = (attempt_score - old_score) * LEARNING_RATE * diff_weight
        new_score = max(0, min(100, old_score + score_delta))

        new_sessions = dim_score.sessions_count + 1
        new_confidence = max(MIN_CONFIDENCE, MAX_CONFIDENCE * math.exp(-0.05 * new_sessions))

        if dim_score.last_practiced_at:
            days_since = (datetime.now(timezone.utc) - dim_score.last_practiced_at).days
            if days_since > 0:
                rate = (new_score - old_score) / max(days_since, 1)
                dim_score.improvement_rate = dim_score.improvement_rate * 0.7 + rate * 0.3

        if dim_score.improvement_rate > 0.5:
            dim_score.trend = TrendDirection.improving
        elif dim_score.improvement_rate < -0.5:
            dim_score.trend = TrendDirection.declining
        else:
            dim_score.trend = TrendDirection.stable

        dim_score.score = new_score
        dim_score.confidence_interval = new_confidence
        dim_score.sessions_count = new_sessions
        dim_score.last_practiced_at = datetime.now(timezone.utc)
        dim_score.updated_at = datetime.now(timezone.utc)

    all_dims = await db.execute(select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id))
    all_dim_scores = all_dims.scalars().all()
    if all_dim_scores:
        profile.overall_score = sum(d.score for d in all_dim_scores) / len(all_dim_scores)
        recent = [d.improvement_rate for d in all_dim_scores if d.improvement_rate != 0]
        if recent:
            profile.learning_velocity = max(0.1, min(3.0, 1.0 + (sum(recent) / len(recent)) * 0.5))

    profile.last_analysis_at = datetime.now(timezone.utc)
    profile.updated_at = datetime.now(timezone.utc)


async def get_cognitive_profile(db: AsyncSession, user_id: str) -> dict:
    profile = await get_or_create_profile(db, user_id)
    result = await db.execute(select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id))
    dimensions = result.scalars().all()
    dim_data = {}
    for dim in dimensions:
        dim_data[dim.dimension.value] = {
            "score": round(dim.score, 1),
            "confidence_interval": round(dim.confidence_interval, 1),
            "trend": dim.trend.value,
            "improvement_rate": round(dim.improvement_rate, 2),
            "sessions_count": dim.sessions_count,
            "last_practiced_at": dim.last_practiced_at.isoformat() if dim.last_practiced_at else None,
        }
    return {
        "overall_score": round(profile.overall_score, 1),
        "learning_velocity": round(profile.learning_velocity, 2),
        "fatigue_score": round(profile.fatigue_score, 1),
        "engagement_score": round(profile.engagement_score, 1),
        "dimensions": dim_data,
        "last_analysis_at": profile.last_analysis_at.isoformat() if profile.last_analysis_at else None,
    }


async def get_dimension_summary(db: AsyncSession, user_id: str) -> list[dict]:
    profile = await get_or_create_profile(db, user_id)
    result = await db.execute(select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id))
    dimensions = result.scalars().all()
    return [
        {"dimension": dim.dimension.value, "score": round(dim.score, 1), "trend": dim.trend.value, "improvement_rate": round(dim.improvement_rate, 2)}
        for dim in sorted(dimensions, key=lambda d: d.score, reverse=True)
    ]
