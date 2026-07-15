"""Prediction Engine - Forecast future performance and behavior."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.user import User
from app.models.challenge import ChallengeAttempt, AttemptStatus
from app.models.cognitive_profile import CognitiveDimensionScore, Prediction
from app.ai.cognitive_profile.service import get_or_create_profile


async def predict_next_week_score(db: AsyncSession, user_id: str) -> dict:
    now = datetime.now(timezone.utc)
    week_ago = now - timedelta(days=7)
    two_weeks_ago = now - timedelta(days=14)

    result = await db.execute(
        select(ChallengeAttempt.overall_score, ChallengeAttempt.evaluated_at)
        .where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= two_weeks_ago)
        .order_by(ChallengeAttempt.evaluated_at.desc())
    )
    attempts = result.all()

    if len(attempts) < 3:
        return {"predicted_score": 50.0, "confidence": 0.3, "explanation": "Not enough data. Complete more challenges!", "factors": {"data_points": len(attempts)}}

    recent = [a[0] for a in attempts if a[0] and a[1] >= week_ago]
    older = [a[0] for a in attempts if a[0] and a[1] < week_ago]
    recent_avg = sum(recent) / len(recent) if recent else 50
    older_avg = sum(older) / len(older) if older else recent_avg
    trend = recent_avg - older_avg
    predicted = recent_avg + trend * 0.3
    predicted = predicted * 0.9 + 50 * 0.1
    predicted = max(0, min(100, predicted))

    all_scores = [a[0] for a in attempts if a[0]]
    variance = sum((s - sum(all_scores)/len(all_scores))**2 for s in all_scores) / len(all_scores) if all_scores else 100
    confidence = max(0.3, min(0.9, 1 - variance / 1000))

    return {
        "predicted_score": round(predicted, 1),
        "confidence": round(confidence, 2),
        "trend": "improving" if trend > 1 else "declining" if trend < -1 else "stable",
        "explanation": f"Predicted score: {predicted:.0f}. Trend: {'improving' if trend > 1 else 'stable' if abs(trend) <= 1 else 'declining'}.",
        "factors": {"recent_average": round(recent_avg, 1), "older_average": round(older_avg, 1), "trend": round(trend, 2), "data_points": len(attempts)},
    }


async def predict_streak_risk(db: AsyncSession, user_id: str) -> dict:
    now = datetime.now(timezone.utc)
    user_result = await db.execute(select(User).where(User.id == user_id))
    user = user_result.scalar_one_or_none()
    if not user:
        return {"risk": 0.5, "explanation": "No user data"}

    streak = user.streak_days or 0
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    today_result = await db.execute(select(func.count(ChallengeAttempt.id)).where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= today_start))
    practiced_today = (today_result.scalar() or 0) > 0

    week_ago = now - timedelta(days=7)
    week_result = await db.execute(select(func.count(ChallengeAttempt.id)).where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= week_ago))
    week_count = week_result.scalar() or 0

    risk = 0.3
    if not practiced_today: risk += 0.3
    if week_count < 3: risk += 0.2
    if streak > 14: risk -= 0.1
    risk = max(0, min(1, risk))

    return {"risk": round(risk, 2), "streak_days": streak, "practiced_today": practiced_today, "explanation": "High risk!" if risk > 0.7 else "Moderate risk." if risk > 0.4 else "Low risk."}


async def predict_burnout_risk(db: AsyncSession, user_id: str) -> dict:
    now = datetime.now(timezone.utc)
    thirty_days_ago = now - timedelta(days=30)
    result = await db.execute(
        select(func.date(ChallengeAttempt.evaluated_at).label("day"), func.count(ChallengeAttempt.id).label("count"), func.avg(ChallengeAttempt.overall_score).label("avg_score"))
        .where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= thirty_days_ago)
        .group_by(func.date(ChallengeAttempt.evaluated_at))
    )
    daily_data = result.all()
    if len(daily_data) < 7:
        return {"risk": 0.2, "explanation": "Not enough data.", "factors": {}}

    counts = [d[1] for d in daily_data]
    scores = [float(d[2]) for d in daily_data if d[2]]
    avg_daily = sum(counts) / len(counts)
    score_trend = (sum(scores[-7:]) / max(len(scores[-7:]), 1)) - (sum(scores[:7]) / max(len(scores[:7]), 1)) if len(scores) >= 14 else 0

    risk = 0.2
    if avg_daily > 5: risk += 0.2
    if score_trend < -5: risk += 0.2
    if len(daily_data) < 15: risk += 0.15
    risk = max(0, min(1, risk))

    return {"risk": round(risk, 2), "avg_daily_challenges": round(avg_daily, 1), "score_trend": round(score_trend, 1), "active_days": len(daily_data), "explanation": "High burnout risk!" if risk > 0.6 else "Moderate risk." if risk > 0.3 else "Low risk.", "factors": {"volume": "high" if avg_daily > 5 else "moderate", "trend": "declining" if score_trend < -5 else "stable"}}


async def predict_skill_growth(db: AsyncSession, user_id: str, dimension: str) -> dict:
    profile = await get_or_create_profile(db, user_id)
    result = await db.execute(select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id, CognitiveDimensionScore.dimension == dimension))
    dim_score = result.scalar_one_or_none()
    if not dim_score:
        return {"current_score": 50, "predicted_30_days": 50, "growth_rate": 0, "explanation": "No data available."}

    current = dim_score.score
    rate = dim_score.improvement_rate
    predicted_30 = max(0, min(100, current + rate * 30))
    milestones = {}
    for target in [60, 70, 80, 90]:
        if current < target and rate > 0:
            milestones[f"reach_{target}"] = max(1, int((target - current) / rate))

    return {"current_score": round(current, 1), "predicted_30_days": round(predicted_30, 1), "growth_rate": round(rate, 3), "milestones": milestones, "explanation": f"Expected to reach {predicted_30:.0f} in 30 days."}


async def get_all_predictions(db: AsyncSession, user_id: str) -> dict:
    return {
        "next_week_score": await predict_next_week_score(db, user_id),
        "streak_risk": await predict_streak_risk(db, user_id),
        "burnout_risk": await predict_burnout_risk(db, user_id),
    }
