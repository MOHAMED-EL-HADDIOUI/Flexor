"""Prediction Engine - Forecast future performance and behavior."""
import math
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus
from app.models.cognitive_profile import (
    CognitiveProfile, CognitiveDimensionScore, Prediction,
)
from app.services.intelligence.cognitive_profile import get_or_create_profile


async def predict_next_week_score(db: AsyncSession, user_id: str) -> dict:
    """Predict the user's score for next week."""
    now = datetime.now(timezone.utc)
    week_ago = now - timedelta(days=7)
    two_weeks_ago = now - timedelta(days=14)

    # Get recent attempts
    result = await db.execute(
        select(ChallengeAttempt.overall_score, ChallengeAttempt.evaluated_at)
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= two_weeks_ago,
        )
        .order_by(ChallengeAttempt.evaluated_at.desc())
    )
    attempts = result.all()

    if len(attempts) < 3:
        return {
            "predicted_score": 50.0,
            "confidence": 0.3,
            "explanation": "Not enough data for accurate prediction. Complete more challenges!",
            "factors": {"data_points": len(attempts)},
        }

    # Split into recent and older
    recent = [a[0] for a in attempts if a[0] and a[1] >= week_ago]
    older = [a[0] for a in attempts if a[0] and a[1] < week_ago]

    recent_avg = sum(recent) / len(recent) if recent else 50
    older_avg = sum(older) / len(older) if older else recent_avg

    # Calculate trend
    trend = recent_avg - older_avg

    # Predict with momentum
    momentum_factor = 0.3
    predicted = recent_avg + trend * momentum_factor

    # Apply regression to mean
    regression_factor = 0.1
    predicted = predicted * (1 - regression_factor) + 50 * regression_factor

    predicted = max(0, min(100, predicted))

    # Calculate confidence based on data consistency
    all_scores = [a[0] for a in attempts if a[0]]
    if all_scores:
        variance = sum((s - sum(all_scores)/len(all_scores))**2 for s in all_scores) / len(all_scores)
        confidence = max(0.3, min(0.9, 1 - variance / 1000))
    else:
        confidence = 0.3

    explanation = _generate_score_prediction_explanation(predicted, trend, recent_avg, older_avg)

    return {
        "predicted_score": round(predicted, 1),
        "confidence": round(confidence, 2),
        "trend": "improving" if trend > 1 else "declining" if trend < -1 else "stable",
        "explanation": explanation,
        "factors": {
            "recent_average": round(recent_avg, 1),
            "older_average": round(older_avg, 1),
            "trend": round(trend, 2),
            "data_points": len(attempts),
        },
    }


async def predict_streak_risk(db: AsyncSession, user_id: str) -> dict:
    """Predict risk of losing the current streak."""
    now = datetime.now(timezone.utc)

    # Get user's streak
    user_result = await db.execute(select(User).where(User.id == user_id))
    user = user_result.scalar_one_or_none()
    if not user:
        return {"risk": 0.5, "explanation": "No user data available"}

    streak = user.streak_days or 0

    # Check if user has practiced today
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    today_result = await db.execute(
        select(func.count(ChallengeAttempt.id))
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= today_start,
        )
    )
    practiced_today = (today_result.scalar() or 0) > 0

    # Get recent practice pattern
    week_ago = now - timedelta(days=7)
    week_result = await db.execute(
        select(func.count(ChallengeAttempt.id))
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= week_ago,
        )
    )
    week_count = week_result.scalar() or 0

    # Calculate risk factors
    risk = 0.3  # Base risk

    if not practiced_today:
        risk += 0.3  # Haven't practiced today

    if week_count < 3:
        risk += 0.2  # Low activity this week

    if streak > 14:
        risk -= 0.1  # Strong streak = more likely to maintain

    risk = max(0, min(1, risk))

    if risk > 0.7:
        explanation = "High risk! You haven't practiced today. Complete a challenge now to save your streak!"
    elif risk > 0.4:
        explanation = "Moderate risk. Try to complete at least one challenge today."
    else:
        explanation = "Low risk. You're on track to maintain your streak!"

    return {
        "risk": round(risk, 2),
        "streak_days": streak,
        "practiced_today": practiced_today,
        "explanation": explanation,
    }


async def predict_burnout_risk(db: AsyncSession, user_id: str) -> dict:
    """Predict risk of burnout based on activity patterns."""
    now = datetime.now(timezone.utc)
    thirty_days_ago = now - timedelta(days=30)

    # Get daily activity
    result = await db.execute(
        select(
            func.date(ChallengeAttempt.evaluated_at).label("day"),
            func.count(ChallengeAttempt.id).label("count"),
            func.avg(ChallengeAttempt.overall_score).label("avg_score"),
        )
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= thirty_days_ago,
        )
        .group_by(func.date(ChallengeAttempt.evaluated_at))
    )
    daily_data = result.all()

    if len(daily_data) < 7:
        return {
            "risk": 0.2,
            "explanation": "Not enough data to assess burnout risk.",
            "factors": {},
        }

    # Analyze patterns
    counts = [d[1] for d in daily_data]
    scores = [float(d[2]) for d in daily_data if d[2]]

    avg_daily = sum(counts) / len(counts)
    score_trend = (sum(scores[-7:]) / max(len(scores[-7:]), 1)) - (sum(scores[:7]) / max(len(scores[:7]), 1)) if len(scores) >= 14 else 0

    # Calculate risk factors
    risk = 0.2

    # High volume
    if avg_daily > 5:
        risk += 0.2

    # Declining scores
    if score_trend < -5:
        risk += 0.2

    # Inconsistent activity
    if len(daily_data) < 15:  # Less than half the month active
        risk += 0.15

    risk = max(0, min(1, risk))

    if risk > 0.6:
        explanation = "High burnout risk detected. Consider taking a break or reducing challenge intensity."
    elif risk > 0.3:
        explanation = "Moderate burnout risk. Balance challenge difficulty with rest days."
    else:
        explanation = "Low burnout risk. You're maintaining a healthy pace!"

    return {
        "risk": round(risk, 2),
        "avg_daily_challenges": round(avg_daily, 1),
        "score_trend": round(score_trend, 1),
        "active_days": len(daily_data),
        "explanation": explanation,
        "factors": {
            "volume": "high" if avg_daily > 5 else "moderate" if avg_daily > 2 else "low",
            "trend": "declining" if score_trend < -5 else "improving" if score_trend > 5 else "stable",
            "consistency": "high" if len(daily_data) > 20 else "moderate" if len(daily_data) > 10 else "low",
        },
    }


async def predict_skill_growth(db: AsyncSession, user_id: str, dimension: str) -> dict:
    """Predict skill growth trajectory for a specific dimension."""
    profile = await get_or_create_profile(db, user_id)

    # Get dimension score
    result = await db.execute(
        select(CognitiveDimensionScore).where(
            CognitiveDimensionScore.profile_id == profile.id,
            CognitiveDimensionScore.dimension == dimension,
        )
    )
    dim_score = result.scalar_one_or_none()

    if not dim_score:
        return {
            "current_score": 50,
            "predicted_30_days": 50,
            "growth_rate": 0,
            "explanation": "No data available for this dimension.",
        }

    current = dim_score.score
    improvement_rate = dim_score.improvement_rate

    # Predict 30-day growth
    growth_per_day = improvement_rate
    predicted_30 = current + growth_per_day * 30
    predicted_30 = max(0, min(100, predicted_30))

    # Estimate time to reach milestones
    milestones = {}
    for target in [60, 70, 80, 90]:
        if current < target and growth_per_day > 0:
            days = (target - current) / growth_per_day
            milestones[f"reach_{target}"] = max(1, int(days))

    explanation = _generate_growth_explanation(current, predicted_30, growth_per_day, milestones)

    return {
        "current_score": round(current, 1),
        "predicted_30_days": round(predicted_30, 1),
        "growth_rate": round(growth_per_day, 3),
        "milestones": milestones,
        "explanation": explanation,
    }


def _generate_score_prediction_explanation(predicted: float, trend: float, recent: float, older: float) -> str:
    """Generate explanation for score prediction."""
    if trend > 2:
        return f"Based on your improving trend (+{trend:.1f}/week), you're predicted to score {predicted:.0f} next week."
    elif trend < -2:
        return f"Your scores have been declining ({trend:.1f}/week). Focus on consistency to improve."
    else:
        return f"Your performance has been stable around {recent:.0f}. Expect similar results next week."


def _generate_growth_explanation(current: float, predicted: float, rate: float, milestones: dict) -> str:
    """Generate explanation for skill growth prediction."""
    growth = predicted - current

    if growth > 5:
        return f"You're on a strong growth trajectory! Expected to reach {predicted:.0f} in 30 days."
    elif growth > 0:
        return f"Steady improvement expected. You'll likely reach {predicted:.0f} in 30 days."
    elif growth > -2:
        return f"Your skills are maintaining. Practice more to see growth."
    else:
        return f"Skills may be declining. Regular practice is recommended to maintain your level."


async def get_all_predictions(db: AsyncSession, user_id: str) -> dict:
    """Get all predictions for a user."""
    score_pred = await predict_next_week_score(db, user_id)
    streak_risk = await predict_streak_risk(db, user_id)
    burnout_risk = await predict_burnout_risk(db, user_id)

    return {
        "next_week_score": score_pred,
        "streak_risk": streak_risk,
        "burnout_risk": burnout_risk,
    }
