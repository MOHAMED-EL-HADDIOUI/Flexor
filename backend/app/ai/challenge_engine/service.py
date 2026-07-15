"""Adaptive Challenge Engine - Dynamically selects challenges based on user profile."""
import random
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus
from app.models.cognitive_profile import CognitiveDimensionScore
from app.ai.cognitive_profile.service import get_or_create_profile


WEAKNESS_PRIORITY = 0.6
STRENGTH_PRIORITY = 0.3
NOVELTY_PRIORITY = 0.1

CATEGORY_TO_DIMS = {
    "critical_thinking": ["critical_thinking", "logical_reasoning"],
    "decision": ["decision_making", "logical_reasoning"],
    "coding": ["coding", "logical_reasoning"],
    "bug_fixing": ["coding", "critical_thinking"],
    "writing": ["writing", "communication"],
    "communication": ["communication", "writing"],
    "memory": ["memory", "focus"],
    "math": ["logical_reasoning"],
    "system_design": ["systems_thinking", "critical_thinking"],
    "product_design": ["creativity", "decision_making"],
    "presentation": ["communication", "creativity"],
    "interview": ["communication", "confidence"],
}


async def get_adaptive_challenge(db: AsyncSession, user_id: str) -> dict | None:
    profile = await get_or_create_profile(db, user_id)

    thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
    recent_result = await db.execute(
        select(ChallengeAttempt)
        .where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= thirty_days_ago)
        .order_by(ChallengeAttempt.evaluated_at.desc())
        .limit(50)
    )
    recent_attempts = recent_result.scalars().all()
    recent_challenge_ids = {a.challenge_id for a in recent_attempts[:10]}

    challenges_result = await db.execute(select(Challenge).where(Challenge.is_active == True))
    all_challenges = challenges_result.scalars().all()
    if not all_challenges:
        return None

    dims_result = await db.execute(select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id))
    dimensions = {d.dimension.value: d for d in dims_result.scalars().all()}

    scored = []
    for challenge in all_challenges:
        score = _score_challenge(challenge, dimensions, recent_challenge_ids, recent_attempts, profile.learning_velocity)
        scored.append((challenge, score))

    scored.sort(key=lambda x: x[1], reverse=True)
    top = scored[:5]
    weights = [max(0.1, s) for _, s in top]
    selected = random.choices(top, weights=weights, k=1)[0]
    challenge = selected[0]

    return {
        "challenge_id": challenge.id,
        "title": challenge.title,
        "category": challenge.category.value,
        "difficulty": challenge.difficulty.value,
        "explanation": _generate_explanation(challenge, dimensions),
        "reasons": _get_reasons(challenge, dimensions, recent_attempts),
    }


def _score_challenge(challenge, dimensions, recent_ids, recent_attempts, learning_velocity):
    score = 50.0
    score += _calculate_weakness_priority(challenge, dimensions) * 30
    score += _calculate_difficulty_score(challenge, dimensions) * 10
    if challenge.id not in recent_ids:
        score += 5
    score += _calculate_spacing_score(recent_attempts) * 5
    recent_failures = [a for a in recent_attempts if a.challenge_id == challenge.id and (a.overall_score or 0) < 50]
    if recent_failures:
        score -= 10
    if learning_velocity > 1.5 and challenge.difficulty in ["hard", "expert"]:
        score += 5
    elif learning_velocity < 0.7 and challenge.difficulty in ["easy", "medium"]:
        score += 5
    return max(0, score)


def _calculate_weakness_priority(challenge, dimensions):
    relevant = CATEGORY_TO_DIMS.get(challenge.category.value, ["logical_reasoning"])
    low = sum(1 for d in relevant if d in dimensions and dimensions[d].score < 40)
    low += sum(0.5 for d in relevant if d in dimensions and 40 <= dimensions[d].score < 60)
    return min(1.0, low / max(len(relevant), 1))


def _calculate_difficulty_score(challenge, dimensions):
    relevant = CATEGORY_TO_DIMS.get(challenge.category.value, ["logical_reasoning"])
    scores = [dimensions[d].score for d in relevant if d in dimensions]
    avg = sum(scores) / len(scores) if scores else 50
    if avg < 30: ideal = "easy"
    elif avg < 55: ideal = "medium"
    elif avg < 80: ideal = "hard"
    else: ideal = "expert"
    order = {"easy": 0, "medium": 1, "hard": 2, "expert": 3}
    dist = abs(order.get(ideal, 1) - order.get(challenge.difficulty.value, 1))
    return max(0, 1.0 - dist * 0.3)


def _calculate_spacing_score(recent_attempts):
    if not recent_attempts:
        return 1.0
    last = max((a.evaluated_at for a in recent_attempts if a.evaluated_at), default=datetime.now(timezone.utc))
    days = (datetime.now(timezone.utc) - last).days
    if days < 2: return 0.3
    elif days < 7: return 1.0
    elif days < 14: return 0.8
    else: return 0.6


def _generate_explanation(challenge, dimensions):
    parts = []
    dim_name = CATEGORY_TO_DIMS.get(challenge.category.value, [None])[0]
    if dim_name and dim_name in dimensions:
        dim = dimensions[dim_name]
        if dim.score < 40:
            parts.append(f"Your {dim_name.replace('_', ' ')} score is {dim.score:.0f}, which is an area for improvement")
        elif dim.score > 75:
            parts.append(f"Your {dim_name.replace('_', ' ')} score is {dim.score:.0f}, let's challenge you further")
    if challenge.difficulty in ["hard", "expert"]:
        parts.append(f"This {challenge.difficulty} challenge will push your limits")
    parts.append("Based on your recent performance, this is the right challenge for you")
    return ". ".join(parts) + "."


def _get_reasons(challenge, dimensions, recent_attempts):
    reasons = []
    dim_name = CATEGORY_TO_DIMS.get(challenge.category.value, [None])[0]
    if dim_name and dim_name in dimensions:
        dim = dimensions[dim_name]
        if dim.score < 40:
            reasons.append(f"Weakness detected in {dim_name.replace('_', ' ')}")
        if dim.trend == "declining":
            reasons.append(f"{dim_name.replace('_', ' ')} has been declining")
    if challenge.difficulty in ["hard", "expert"]:
        reasons.append("Ready for advanced difficulty")
    return reasons if reasons else ["Balanced challenge for continued growth"]
