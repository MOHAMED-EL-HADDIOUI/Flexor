"""Cognitive Fitness Model - Weighted scoring with multiple factors."""
import math
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus, Difficulty
from app.models.cognitive_profile import CognitiveProfile
from app.services.intelligence.cognitive_profile import get_or_create_profile


# Weight factors for cognitive fitness score
WEIGHTS = {
    "completion_rate": 0.15,
    "accuracy": 0.20,
    "consistency": 0.15,
    "difficulty": 0.10,
    "improvement": 0.10,
    "retention": 0.10,
    "time_efficiency": 0.10,
    "diversity": 0.05,
    "confidence": 0.05,
}

DIFFICULTY_MULTIPLIERS = {
    "easy": 0.7,
    "medium": 1.0,
    "hard": 1.3,
    "expert": 1.6,
}

RECENCY_HALF_LIFE = 14  # days


async def calculate_fitness_score(db: AsyncSession, user_id: str, period: str = "all_time") -> dict:
    """
    Calculate comprehensive cognitive fitness score.
    
    Returns:
        - overall_score: 0-100
        - breakdown: individual factor scores
        - explanation: human-readable explanation
        - skill_scores: per-category scores
    """
    # Get time window
    now = datetime.now(timezone.utc)
    if period == "daily":
        start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
    elif period == "weekly":
        start_date = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
    elif period == "monthly":
        start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    else:
        start_date = datetime.min.replace(tzinfo=timezone.utc)

    # Get attempts in period
    result = await db.execute(
        select(ChallengeAttempt)
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= start_date,
        )
        .order_by(ChallengeAttempt.evaluated_at.desc())
    )
    attempts = result.scalars().all()

    if not attempts:
        return {
            "overall_score": 0.0,
            "breakdown": {},
            "explanation": "No challenges completed in this period.",
            "skill_scores": {},
            "period": period,
        }

    # Get challenge details for each attempt
    challenge_map = {}
    for attempt in attempts:
        if attempt.challenge_id not in challenge_map:
            ch_result = await db.execute(
                select(Challenge).where(Challenge.id == attempt.challenge_id)
            )
            challenge_map[attempt.challenge_id] = ch_result.scalar_one_or_none()

    # Calculate factors
    breakdown = {}

    # 1. Completion Rate
    total_possible = max(len(attempts), 1)
    completed = len([a for a in attempts if a.overall_score and a.overall_score > 0])
    breakdown["completion_rate"] = min(100, (completed / total_possible) * 100)

    # 2. Accuracy
    scores = [a.overall_score for a in attempts if a.overall_score is not None]
    breakdown["accuracy"] = sum(scores) / len(scores) if scores else 0

    # 3. Consistency (streak-like metric)
    if len(attempts) >= 2:
        dates = sorted(set(a.evaluated_at.date() for a in attempts if a.evaluated_at))
        if len(dates) >= 2:
            gaps = [(dates[i+1] - dates[i]).days for i in range(len(dates)-1)]
            avg_gap = sum(gaps) / len(gaps)
            breakdown["consistency"] = max(0, min(100, 100 - avg_gap * 10))
        else:
            breakdown["consistency"] = 50
    else:
        breakdown["consistency"] = 50

    # 4. Difficulty
    diff_scores = []
    for a in attempts:
        ch = challenge_map.get(a.challenge_id)
        if ch:
            mult = DIFFICULTY_MULTIPLIERS.get(ch.difficulty, 1.0)
            diff_scores.append((a.overall_score or 50) * mult)
    breakdown["difficulty"] = min(100, sum(diff_scores) / len(diff_scores) if diff_scores else 50)

    # 5. Improvement
    if len(scores) >= 4:
        mid = len(scores) // 2
        recent_avg = sum(scores[:mid]) / mid
        older_avg = sum(scores[mid:]) / (len(scores) - mid)
        improvement = ((recent_avg - older_avg) / max(older_avg, 1)) * 100
        breakdown["improvement"] = max(0, min(100, 50 + improvement))
    else:
        breakdown["improvement"] = 50

    # 6. Retention (performance over time)
    if len(attempts) >= 3:
        recent_scores = [a.overall_score for a in attempts[:5] if a.overall_score]
        older_scores = [a.overall_score for a in attempts[5:10] if a.overall_score]
        if recent_scores and older_scores:
            retention = (sum(recent_scores) / len(recent_scores)) / (sum(older_scores) / len(older_scores)) * 100
            breakdown["retention"] = max(0, min(100, retention))
        else:
            breakdown["retention"] = 70
    else:
        breakdown["retention"] = 70

    # 7. Time Efficiency
    time_scores = []
    for a in attempts:
        ch = challenge_map.get(a.challenge_id)
        if ch and a.time_taken_seconds:
            efficiency = ch.time_limit_seconds / max(a.time_taken_seconds, 1)
            time_scores.append(min(100, efficiency * 50))
    breakdown["time_efficiency"] = sum(time_scores) / len(time_scores) if time_scores else 50

    # 8. Diversity
    categories = set()
    for a in attempts:
        ch = challenge_map.get(a.challenge_id)
        if ch:
            categories.add(ch.category.value)
    breakdown["diversity"] = min(100, len(categories) * 15)

    # 9. Confidence (based on AI hint usage)
    independent = [a for a in attempts if not a.used_ai_hint]
    breakdown["confidence"] = min(100, (len(independent) / max(len(attempts), 1)) * 100)

    # Calculate weighted overall score
    overall = sum(breakdown.get(factor, 50) * weight for factor, weight in WEIGHTS.items())

    # Calculate skill scores
    skill_scores = _calculate_skill_scores(attempts, challenge_map)

    # Generate explanation
    explanation = _generate_score_explanation(overall, breakdown, skill_scores)

    return {
        "overall_score": round(overall, 1),
        "breakdown": {k: round(v, 1) for k, v in breakdown.items()},
        "explanation": explanation,
        "skill_scores": skill_scores,
        "period": period,
        "total_challenges": len(attempts),
    }


def _calculate_skill_scores(attempts: list, challenge_map: dict) -> dict:
    """Calculate per-category skill scores."""
    category_scores = {}
    for attempt in attempts:
        ch = challenge_map.get(attempt.challenge_id)
        if ch and attempt.overall_score is not None:
            cat = ch.category.value
            if cat not in category_scores:
                category_scores[cat] = []
            category_scores[cat].append(attempt.overall_score)

    return {
        cat: round(sum(scores) / len(scores), 1)
        for cat, scores in category_scores.items()
    }


def _generate_score_explanation(overall: float, breakdown: dict, skill_scores: dict) -> str:
    """Generate human-readable explanation of the score."""
    parts = []

    if overall >= 80:
        parts.append("Excellent cognitive fitness! You're performing at a high level.")
    elif overall >= 60:
        parts.append("Good cognitive fitness. You're making steady progress.")
    elif overall >= 40:
        parts.append("Developing cognitive fitness. Keep practicing to improve.")
    else:
        parts.append("Building your cognitive fitness foundation. Every rep counts.")

    # Highlight strengths
    strengths = [(k, v) for k, v in breakdown.items() if v >= 75]
    if strengths:
        parts.append(f"Your strengths include {strengths[0][0].replace('_', ' ')} ({strengths[0][1]:.0f}).")

    # Highlight areas for improvement
    weaknesses = [(k, v) for k, v in breakdown.items() if v < 50]
    if weaknesses:
        parts.append(f"Focus on improving {weaknesses[0][0].replace('_', ' ')} ({weaknesses[0][1]:.0f}).")

    # Best skill
    if skill_scores:
        best = max(skill_scores.items(), key=lambda x: x[1])
        parts.append(f"Your best skill is {best[0].replace('_', ' ')} ({best[1]:.0f}).")

    return " ".join(parts)


async def get_fitness_history(db: AsyncSession, user_id: str, days: int = 30) -> list[dict]:
    """Get daily fitness scores for the past N days."""
    now = datetime.now(timezone.utc)
    history = []

    for i in range(days - 1, -1, -1):
        day = (now - timedelta(days=i)).date()
        day_start = datetime.combine(day, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)

        result = await db.execute(
            select(func.count(ChallengeAttempt.id), func.avg(ChallengeAttempt.overall_score))
            .where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
                ChallengeAttempt.evaluated_at >= day_start,
                ChallengeAttempt.evaluated_at < day_end,
            )
        )
        row = result.one()

        history.append({
            "date": day.isoformat(),
            "challenges": row[0] or 0,
            "avg_score": round(float(row[1] or 0), 1),
        })

    return history
