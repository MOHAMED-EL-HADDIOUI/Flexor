"""Cognitive Fitness Model - Weighted scoring with multiple factors."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus
from app.ai.cognitive_profile.service import get_or_create_profile


WEIGHTS = {
    "completion_rate": 0.15, "accuracy": 0.20, "consistency": 0.15,
    "difficulty": 0.10, "improvement": 0.10, "retention": 0.10,
    "time_efficiency": 0.10, "diversity": 0.05, "confidence": 0.05,
}
DIFFICULTY_MULTIPLIERS = {"easy": 0.7, "medium": 1.0, "hard": 1.3, "expert": 1.6}


async def calculate_fitness_score(db: AsyncSession, user_id: str, period: str = "all_time") -> dict:
    now = datetime.now(timezone.utc)
    if period == "daily":
        start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
    elif period == "weekly":
        start_date = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
    elif period == "monthly":
        start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    else:
        start_date = datetime.min.replace(tzinfo=timezone.utc)

    result = await db.execute(
        select(ChallengeAttempt)
        .where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= start_date)
        .order_by(ChallengeAttempt.evaluated_at.desc())
    )
    attempts = result.scalars().all()

    if not attempts:
        return {"overall_score": 0.0, "breakdown": {}, "explanation": "No challenges completed in this period.", "skill_scores": {}, "period": period, "total_challenges": 0}

    challenge_map = {}
    for attempt in attempts:
        if attempt.challenge_id not in challenge_map:
            ch_result = await db.execute(select(Challenge).where(Challenge.id == attempt.challenge_id))
            challenge_map[attempt.challenge_id] = ch_result.scalar_one_or_none()

    breakdown = {}
    completed = len([a for a in attempts if a.overall_score and a.overall_score > 0])
    breakdown["completion_rate"] = min(100, (completed / max(len(attempts), 1)) * 100)

    scores = [a.overall_score for a in attempts if a.overall_score is not None]
    breakdown["accuracy"] = sum(scores) / len(scores) if scores else 0

    if len(attempts) >= 2:
        dates = sorted(set(a.evaluated_at.date() for a in attempts if a.evaluated_at))
        if len(dates) >= 2:
            gaps = [(dates[i+1] - dates[i]).days for i in range(len(dates)-1)]
            breakdown["consistency"] = max(0, min(100, 100 - (sum(gaps) / len(gaps)) * 10))
        else:
            breakdown["consistency"] = 50
    else:
        breakdown["consistency"] = 50

    diff_scores = [(a.overall_score or 50) * DIFFICULTY_MULTIPLIERS.get(challenge_map.get(a.challenge_id, type('', (), {'difficulty': 'medium'})()).difficulty, 1.0) for a in attempts if challenge_map.get(a.challenge_id)]
    breakdown["difficulty"] = min(100, sum(diff_scores) / len(diff_scores) if diff_scores else 50)

    if len(scores) >= 4:
        mid = len(scores) // 2
        recent_avg = sum(scores[:mid]) / mid
        older_avg = sum(scores[mid:]) / (len(scores) - mid)
        breakdown["improvement"] = max(0, min(100, 50 + ((recent_avg - older_avg) / max(older_avg, 1)) * 100))
    else:
        breakdown["improvement"] = 50

    if len(attempts) >= 3:
        recent = [a.overall_score for a in attempts[:5] if a.overall_score]
        older = [a.overall_score for a in attempts[5:10] if a.overall_score]
        if recent and older:
            breakdown["retention"] = max(0, min(100, (sum(recent)/len(recent)) / (sum(older)/len(older)) * 100))
        else:
            breakdown["retention"] = 70
    else:
        breakdown["retention"] = 70

    time_scores = []
    for a in attempts:
        ch = challenge_map.get(a.challenge_id)
        if ch and a.time_taken_seconds:
            time_scores.append(min(100, (ch.time_limit_seconds / max(a.time_taken_seconds, 1)) * 50))
    breakdown["time_efficiency"] = sum(time_scores) / len(time_scores) if time_scores else 50

    categories = set(challenge_map[a.challenge_id].category.value for a in attempts if challenge_map.get(a.challenge_id))
    breakdown["diversity"] = min(100, len(categories) * 15)

    independent = [a for a in attempts if not a.used_ai_hint]
    breakdown["confidence"] = min(100, (len(independent) / max(len(attempts), 1)) * 100)

    overall = sum(breakdown.get(f, 50) * w for f, w in WEIGHTS.items())
    skill_scores = _calculate_skill_scores(attempts, challenge_map)

    return {
        "overall_score": round(overall, 1),
        "breakdown": {k: round(v, 1) for k, v in breakdown.items()},
        "explanation": _generate_score_explanation(overall, breakdown, skill_scores),
        "skill_scores": skill_scores,
        "period": period,
        "total_challenges": len(attempts),
    }


def _calculate_skill_scores(attempts, challenge_map):
    cat_scores = {}
    for a in attempts:
        ch = challenge_map.get(a.challenge_id)
        if ch and a.overall_score is not None:
            cat = ch.category.value
            cat_scores.setdefault(cat, []).append(a.overall_score)
    return {cat: round(sum(s)/len(s), 1) for cat, s in cat_scores.items()}


def _generate_score_explanation(overall, breakdown, skill_scores):
    parts = []
    if overall >= 80: parts.append("Excellent cognitive fitness!")
    elif overall >= 60: parts.append("Good cognitive fitness. Steady progress.")
    elif overall >= 40: parts.append("Developing cognitive fitness. Keep practicing.")
    else: parts.append("Building your cognitive fitness foundation.")
    strengths = [(k, v) for k, v in breakdown.items() if v >= 75]
    if strengths: parts.append(f"Strengths: {strengths[0][0].replace('_', ' ')} ({strengths[0][1]:.0f}).")
    weaknesses = [(k, v) for k, v in breakdown.items() if v < 50]
    if weaknesses: parts.append(f"Focus on: {weaknesses[0][0].replace('_', ' ')} ({weaknesses[0][1]:.0f}).")
    return " ".join(parts)


async def get_fitness_history(db: AsyncSession, user_id: str, days: int = 30) -> list[dict]:
    now = datetime.now(timezone.utc)
    history = []
    for i in range(days - 1, -1, -1):
        day = (now - timedelta(days=i)).date()
        day_start = datetime.combine(day, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)
        result = await db.execute(
            select(func.count(ChallengeAttempt.id), func.avg(ChallengeAttempt.overall_score))
            .where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= day_start, ChallengeAttempt.evaluated_at < day_end)
        )
        row = result.one()
        history.append({"date": day.isoformat(), "challenges": row[0] or 0, "avg_score": round(float(row[1] or 0), 1)})
    return history
