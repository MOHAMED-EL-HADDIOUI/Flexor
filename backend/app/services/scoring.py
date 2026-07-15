import math
from datetime import datetime, timezone, timedelta

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.user import User, CognitiveLevel
from app.models.challenge import ChallengeAttempt, AttemptStatus, Challenge, Difficulty


LEVEL_THRESHOLDS = [
    (0, CognitiveLevel.beginner),
    (500, CognitiveLevel.explorer),
    (2000, CognitiveLevel.thinker),
    (5000, CognitiveLevel.strategist),
    (15000, CognitiveLevel.mastermind),
]

DIFFICULTY_MULTIPLIER = {
    Difficulty.easy: 1.0,
    Difficulty.medium: 1.5,
    Difficulty.hard: 2.0,
    Difficulty.expert: 3.0,
}


async def update_user_scores(db: AsyncSession, user: User, attempt: ChallengeAttempt):
    xp_earned = _calculate_xp(attempt)
    user.xp += xp_earned

    user.level = _get_level(user.xp)

    cognitive_score = await _calculate_cognitive_score(db, user.id)
    user.cognitive_score = cognitive_score

    dependence = await _calculate_dependence(db, user.id)
    user.ai_dependence_score = dependence

    user.streak_days = await _calculate_streak(db, user.id)
    user.last_active_at = datetime.now(timezone.utc)


def _calculate_xp(attempt: ChallengeAttempt) -> int:
    base_xp = int((attempt.overall_score or 0) * 0.5)

    challenge_result = None
    return base_xp


def _get_level(xp: int) -> CognitiveLevel:
    level = CognitiveLevel.beginner
    for threshold, lvl in LEVEL_THRESHOLDS:
        if xp >= threshold:
            level = lvl
    return level


async def _calculate_cognitive_score(db: AsyncSession, user_id: str) -> float:
    now = datetime.now(timezone.utc)
    thirty_days_ago = now - timedelta(days=30)
    seven_days_ago = now - timedelta(days=7)

    result = await db.execute(
        select(ChallengeAttempt).where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= thirty_days_ago,
        ).order_by(ChallengeAttempt.evaluated_at.desc())
    )
    attempts = result.scalars().all()

    if not attempts:
        return 0.0

    completion_count = len(attempts)
    total_possible = 30
    completion_rate = min(completion_count / total_possible, 1.0)

    avg_accuracy = sum(a.accuracy_score or 0 for a in attempts) / len(attempts)

    streak_bonus = 0
    user_result = await db.execute(select(User).where(User.id == user_id))
    user = user_result.scalar_one()
    if user.streak_days >= 7:
        streak_bonus = min(user.streak_days / 30, 1.0) * 15
    elif user.streak_days >= 3:
        streak_bonus = min(user.streak_days / 30, 1.0) * 10

    difficulty_scores = []
    for a in attempts:
        challenge_result = await db.execute(select(Challenge).where(Challenge.id == a.challenge_id))
        challenge = challenge_result.scalar_one_or_none()
        if challenge:
            multiplier = DIFFICULTY_MULTIPLIER.get(challenge.difficulty, 1.0)
            difficulty_scores.append((a.overall_score or 0) * multiplier)
    difficulty_bonus = min(sum(difficulty_scores) / max(len(difficulty_scores), 1) / 100, 1.0) * 15

    recent_attempts = [a for a in attempts if a.evaluated_at and a.evaluated_at >= seven_days_ago]
    old_attempts = [a for a in attempts if a.evaluated_at and a.evaluated_at < seven_days_ago]

    recent_avg = sum(a.overall_score or 0 for a in recent_attempts) / max(len(recent_attempts), 1) if recent_attempts else 0
    old_avg = sum(a.overall_score or 0 for a in old_attempts) / max(len(old_attempts), 1) if old_attempts else 0
    improvement = min(max((recent_avg - old_avg + 50) / 100, 0), 1.0) * 10

    independent = [a for a in attempts if not a.used_ai_hint]
    independence = min(len(independent) / max(len(attempts), 1), 1.0) * 15

    score = (
        completion_rate * 20
        + avg_accuracy * 0.25
        + streak_bonus
        + difficulty_bonus
        + improvement
        + independence
    )

    recency_weight = 1.0
    if recent_attempts:
        recency_weight = 0.7 + 0.3 * (len(recent_attempts) / max(len(attempts), 1))

    final_score = min(score * recency_weight, 100.0)
    return round(final_score, 1)


async def _calculate_dependence(db: AsyncSession, user_id: str) -> float:
    result = await db.execute(
        select(ChallengeAttempt).where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
        )
    )
    attempts = result.scalars().all()

    if not attempts:
        return 50.0

    hint_count = sum(1 for a in attempts if a.used_ai_hint)
    hint_ratio = hint_count / max(len(attempts), 1)

    quick_abandon = sum(1 for a in attempts if a.time_taken_seconds and a.time_taken_seconds < 30)
    abandon_ratio = quick_abandon / max(len(attempts), 1)

    score = (hint_ratio * 50 + abandon_ratio * 30 + 20)
    return round(min(max(score, 0), 100), 1)


async def _calculate_streak(db: AsyncSession, user_id: str) -> int:
    now = datetime.now(timezone.utc)
    streak = 0

    for i in range(365):
        day = (now - timedelta(days=i)).date()
        day_start = datetime.combine(day, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)

        result = await db.execute(
            select(func.count(ChallengeAttempt.id)).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
                ChallengeAttempt.evaluated_at >= day_start,
                ChallengeAttempt.evaluated_at < day_end,
            )
        )
        count = result.scalar() or 0
        if count > 0:
            streak += 1
        else:
            break

    return streak
