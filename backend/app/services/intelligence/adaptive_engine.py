"""Adaptive Challenge Engine - Dynamically selects challenges based on user profile."""
import random
import math
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_

from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus, ChallengeCategory, Difficulty
from app.models.cognitive_profile import (
    CognitiveProfile, CognitiveDimensionScore, CognitiveDimension,
)
from app.services.intelligence.cognitive_profile import get_or_create_profile


# Difficulty progression thresholds
DIFFICULTY_LEVELS = ["easy", "medium", "hard", "expert"]

# Spacing effect: days between reviews for optimal retention
SPACING_INTERVALS = [1, 3, 7, 14, 30]

# Category priority based on weakness
WEAKNESS_PRIORITY = 0.6
STRENGTH_PRIORITY = 0.3
NOVELTY_PRIORITY = 0.1


async def get_adaptive_challenge(db: AsyncSession, user_id: str) -> dict:
    """
    Select the next challenge adaptively based on user's cognitive profile.
    
    Considers:
    - Current strengths and weaknesses
    - Recent performance
    - Challenge history (avoid repetition)
    - Difficulty progression
    - Spacing effect
    - Learning velocity
    """
    profile = await get_or_create_profile(db, user_id)

    # Get user's recent attempts
    thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
    recent_result = await db.execute(
        select(ChallengeAttempt)
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= thirty_days_ago,
        )
        .order_by(ChallengeAttempt.evaluated_at.desc())
        .limit(50)
    )
    recent_attempts = recent_result.scalars().all()

    # Get recently attempted challenge IDs to avoid repetition
    recent_challenge_ids = {a.challenge_id for a in recent_attempts[:10]}

    # Get all active challenges
    challenges_result = await db.execute(
        select(Challenge).where(Challenge.is_active == True)
    )
    all_challenges = challenges_result.scalars().all()

    if not all_challenges:
        return None

    # Get dimension scores
    dims_result = await db.execute(
        select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id)
    )
    dimensions = {d.dimension.value: d for d in dims_result.scalars().all()}

    # Score each challenge
    scored_challenges = []
    for challenge in all_challenges:
        score = _score_challenge(
            challenge=challenge,
            dimensions=dimensions,
            recent_attempts=recent_attempts,
            recent_challenge_ids=recent_challenge_ids,
            learning_velocity=profile.learning_velocity,
        )
        scored_challenges.append((challenge, score))

    # Sort by score and pick from top candidates with some randomness
    scored_challenges.sort(key=lambda x: x[1], reverse=True)

    # Weighted random selection from top 5
    top_candidates = scored_challenges[:5]
    weights = [max(0.1, score) for _, score in top_candidates]
    total_weight = sum(weights)
    probabilities = [w / total_weight for w in weights]

    selected = random.choices(top_candidates, weights=probabilities, k=1)[0]
    challenge = selected[0]

    # Generate explanation
    explanation = _generate_explanation(challenge, dimensions, recent_attempts)

    return {
        "challenge_id": challenge.id,
        "title": challenge.title,
        "category": challenge.category.value,
        "difficulty": challenge.difficulty.value,
        "explanation": explanation,
        "reasons": _get_reasons(challenge, dimensions, recent_attempts),
    }


def _score_challenge(
    challenge: Challenge,
    dimensions: dict,
    recent_attempts: list,
    recent_challenge_ids: set,
    learning_velocity: float,
) -> float:
    """Score a challenge based on user's profile and history."""
    score = 50.0  # Base score

    # 1. Weakness priority (60%)
    weakness_score = _calculate_weakness_priority(challenge, dimensions)
    score += weakness_score * 30

    # 2. Difficulty appropriateness (20%)
    difficulty_score = _calculate_difficulty_score(challenge, dimensions)
    score += difficulty_score * 10

    # 3. Novelty bonus (10%)
    if challenge.id not in recent_challenge_ids:
        score += 5

    # 4. Spacing effect (10%)
    spacing_score = _calculate_spacing_score(challenge, recent_attempts)
    score += spacing_score * 5

    # 5. Avoid recent failures
    recent_failures = [a for a in recent_attempts if a.challenge_id == challenge.id and (a.overall_score or 0) < 50]
    if recent_failures:
        score -= 10

    # 6. Learning velocity adjustment
    if learning_velocity > 1.5:
        # Fast learner - slightly harder challenges
        if challenge.difficulty in ["hard", "expert"]:
            score += 5
    elif learning_velocity < 0.7:
        # Slow learner - slightly easier challenges
        if challenge.difficulty in ["easy", "medium"]:
            score += 5

    return max(0, score)


def _calculate_weakness_priority(challenge: Challenge, dimensions: dict) -> float:
    """Calculate priority based on weakness in relevant dimensions."""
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

    relevant_dims = CATEGORY_TO_DIMS.get(challenge.category.value, ["logical_reasoning"])

    low_scores = 0
    for dim_name in relevant_dims:
        if dim_name in dimensions:
            dim = dimensions[dim_name]
            if dim.score < 40:
                low_scores += 1
            elif dim.score < 60:
                low_scores += 0.5

    return min(1.0, low_scores / len(relevant_dims))


def _calculate_difficulty_score(challenge: Challenge, dimensions: dict) -> float:
    """Calculate appropriate difficulty based on user's level."""
    # Get average score in relevant dimensions
    CATEGORY_TO_DIMS = {
        "critical_thinking": ["critical_thinking"],
        "coding": ["coding"],
        "writing": ["writing"],
        "memory": ["memory"],
        "math": ["logical_reasoning"],
    }

    relevant_dims = CATEGORY_TO_DIMS.get(challenge.category.value, ["logical_reasoning"])
    scores = [dimensions[d].score for d in relevant_dims if d in dimensions]
    avg_score = sum(scores) / len(scores) if scores else 50

    # Map score to appropriate difficulty
    if avg_score < 30:
        ideal_difficulty = "easy"
    elif avg_score < 55:
        ideal_difficulty = "medium"
    elif avg_score < 80:
        ideal_difficulty = "hard"
    else:
        ideal_difficulty = "expert"

    difficulty_order = {"easy": 0, "medium": 1, "hard": 2, "expert": 3}
    ideal_idx = difficulty_order[ideal_difficulty]
    actual_idx = difficulty_order.get(challenge.difficulty.value, 1)

    # Score is higher when difficulty matches ideal
    distance = abs(ideal_idx - actual_idx)
    return max(0, 1.0 - distance * 0.3)


def _calculate_spacing_score(challenge: Challenge, recent_attempts: list) -> float:
    """Calculate spacing effect score."""
    # Find last attempt for this category
    category_attempts = [a for a in recent_attempts if True]  # All attempts
    if not category_attempts:
        return 1.0  # No history = high priority

    # Check if similar category was practiced recently
    last_practice = max(a.evaluated_at for a in category_attempts if a.evaluated_at)
    days_since = (datetime.now(timezone.utc) - last_practice).days

    # Optimal spacing: 3-7 days between reviews
    if days_since < 2:
        return 0.3  # Too recent
    elif days_since < 7:
        return 1.0  # Optimal
    elif days_since < 14:
        return 0.8  # Slightly overdue
    else:
        return 0.6  # Very overdue, but might be too hard


def _generate_explanation(challenge: Challenge, dimensions: dict, recent_attempts: list) -> str:
    """Generate a human-readable explanation for why this challenge was selected."""
    parts = []

    # Check weakness
    CATEGORY_TO_DIMS = {
        "critical_thinking": "critical_thinking",
        "coding": "coding",
        "writing": "writing",
        "memory": "memory",
    }
    dim_name = CATEGORY_TO_DIMS.get(challenge.category.value)
    if dim_name and dim_name in dimensions:
        dim = dimensions[dim_name]
        if dim.score < 40:
            parts.append(f"Your {dim_name.replace('_', ' ')} score is {dim.score:.0f}, which is an area for improvement")
        elif dim.score > 75:
            parts.append(f"Your {dim_name.replace('_', ' ')} score is {dim.score:.0f}, let's challenge you further")

    # Check difficulty
    if challenge.difficulty in ["hard", "expert"]:
        parts.append(f"This {challenge.difficulty} challenge will push your limits")
    elif challenge.difficulty == "easy":
        parts.append("This is a good warm-up to build confidence")

    # Check recency
    if not recent_attempts:
        parts.append("Great time to start building your cognitive fitness")
    else:
        parts.append("Based on your recent performance, this is the right challenge for you")

    return ". ".join(parts) + "."


def _get_reasons(challenge: Challenge, dimensions: dict, recent_attempts: list) -> list[str]:
    """Get list of reasons for challenge selection."""
    reasons = []

    CATEGORY_TO_DIMS = {
        "critical_thinking": "critical_thinking",
        "coding": "coding",
        "writing": "writing",
        "memory": "memory",
    }
    dim_name = CATEGORY_TO_DIMS.get(challenge.category.value)
    if dim_name and dim_name in dimensions:
        dim = dimensions[dim_name]
        if dim.score < 40:
            reasons.append(f"Weakness detected in {dim_name.replace('_', ' ')}")
        if dim.trend == "declining":
            reasons.append(f"{dim_name.replace('_', ' ')} has been declining")

    if challenge.difficulty in ["hard", "expert"]:
        reasons.append("Ready for advanced difficulty")

    if len([a for a in recent_attempts if (a.overall_score or 0) > 80]) > 3:
        reasons.append("Recent strong performance indicates readiness")

    return reasons if reasons else ["Balanced challenge for continued growth"]
