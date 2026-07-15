"""Skill Decay Detection - Detect forgotten skills and recommend review."""
import math
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus, ChallengeCategory
from app.models.cognitive_profile import (
    CognitiveProfile, CognitiveDimensionScore, CognitiveDimension,
    SkillDecay,
)
from app.services.intelligence.cognitive_profile import get_or_create_profile


# Decay parameters
BASE_DECAY_RATE = 0.05  # 5% per day without practice
MIN_RETENTION = 0.2     # Minimum retention rate
PRIORITY_THRESHOLD = 0.6  # Below this retention = high priority

# Category to dimension mapping
CATEGORY_DIMENSIONS = {
    "critical_thinking": CognitiveDimension.critical_thinking,
    "coding": CognitiveDimension.coding,
    "writing": CognitiveDimension.writing,
    "memory": CognitiveDimension.memory,
    "communication": CognitiveDimension.communication,
    "decision": CognitiveDimension.decision_making,
    "math": CognitiveDimension.logical_reasoning,
    "system_design": CognitiveDimension.systems_thinking,
    "product_design": CognitiveDimension.creativity,
    "bug_fixing": CognitiveDimension.coding,
    "presentation": CognitiveDimension.communication,
    "interview": CognitiveDimension.confidence,
}


async def detect_skill_decay(db: AsyncSession, user_id: str) -> list[dict]:
    """
    Detect skills that are decaying due to lack of practice.
    
    Returns list of skills with:
    - dimension
    - current_score
    - predicted_score
    - days_since_practice
    - retention_rate
    - recommended_review_date
    - priority (1-5, 5 being highest)
    """
    profile = await get_or_create_profile(db, user_id)

    # Get all dimension scores
    dims_result = await db.execute(
        select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id)
    )
    dimensions = {d.dimension: d for d in dims_result.scalars().all()}

    # Get last practice dates for each dimension
    now = datetime.now(timezone.utc)
    decay_items = []

    for dim_enum, dim_score in dimensions.items():
        if dim_score.last_practiced_at:
            days_since = (now - dim_score.last_practiced_at).days
        else:
            days_since = 365  # Never practiced

        # Calculate retention using Ebbinghaus forgetting curve
        retention = math.exp(-BASE_DECAY_RATE * days_since)
        retention = max(MIN_RETENTION, retention)

        # Predict future score
        predicted_score = dim_score.score * retention

        # Calculate priority (1-5)
        if retention < 0.3:
            priority = 5
        elif retention < 0.5:
            priority = 4
        elif retention < 0.7:
            priority = 3
        elif retention < 0.85:
            priority = 2
        else:
            priority = 1

        # Calculate recommended review date
        # Review when retention drops below 70%
        target_retention = 0.7
        days_until_review = max(0, int(-math.log(target_retention) / BASE_DECAY_RATE - days_since))
        review_date = now + timedelta(days=days_until_review)

        decay_items.append({
            "dimension": dim_enum.value,
            "current_score": round(dim_score.score, 1),
            "predicted_score": round(predicted_score, 1),
            "days_since_practice": days_since,
            "retention_rate": round(retention, 3),
            "recommended_review_date": review_date.date().isoformat(),
            "priority": priority,
            "trend": dim_score.trend.value,
        })

    # Sort by priority (highest first)
    decay_items.sort(key=lambda x: (-x["priority"], x["retention_rate"]))

    # Update database
    for item in decay_items:
        result = await db.execute(
            select(SkillDecay).where(
                SkillDecay.user_id == user_id,
                SkillDecay.dimension == CognitiveDimension(item["dimension"]),
            )
        )
        decay_record = result.scalar_one_or_none()

        if not decay_record:
            decay_record = SkillDecay(
                user_id=user_id,
                dimension=CognitiveDimension(item["dimension"]),
            )
            db.add(decay_record)

        decay_record.current_score = item["current_score"]
        decay_record.predicted_score = item["predicted_score"]
        decay_record.days_since_practice = item["days_since_practice"]
        decay_record.retention_rate = item["retention_rate"]
        decay_record.decay_rate = BASE_DECAY_RATE
        decay_record.recommended_review_date = datetime.fromisoformat(item["recommended_review_date"]).replace(tzinfo=timezone.utc)
        decay_record.priority = item["priority"]
        decay_record.updated_at = now

    await db.flush()

    return decay_items


async def get_decay_alerts(db: AsyncSession, user_id: str) -> list[dict]:
    """Get actionable decay alerts for the user."""
    decay_items = await detect_skill_decay(db, user_id)

    alerts = []
    for item in decay_items:
        if item["priority"] >= 3:
            alert = {
                "type": "skill_decay",
                "severity": "warning" if item["priority"] >= 4 else "info",
                "dimension": item["dimension"].replace("_", " ").title(),
                "message": _generate_decay_message(item),
                "action": f"Practice {item['dimension'].replace('_', ' ')} challenges",
                "priority": item["priority"],
            }
            alerts.append(alert)

    return alerts


def _generate_decay_message(item: dict) -> str:
    """Generate a human-readable decay alert message."""
    dim_name = item["dimension"].replace("_", " ")
    days = item["days_since_practice"]

    if days == 0:
        return f"You haven't practiced {dim_name} yet. Start building this skill!"
    elif days <= 7:
        return f"It's been {days} days since your last {dim_name} practice. Keep it fresh!"
    elif days <= 14:
        return f"You haven't practiced {dim_name} in {days} days. Your skills may be getting rusty."
    elif days <= 30:
        return f"It's been {days} days since your last {dim_name} session. Consider reviewing soon."
    else:
        return f"You haven't practiced {dim_name} in over a month ({days} days). Significant decay may have occurred."


async def get_retention_forecast(db: AsyncSession, user_id: str, days_ahead: int = 30) -> list[dict]:
    """Forecast skill retention over the next N days."""
    decay_items = await detect_skill_decay(db, user_id)
    now = datetime.now(timezone.utc)

    forecast = []
    for item in decay_items:
        daily_forecast = []
        for d in range(0, days_ahead + 1, 7):  # Weekly intervals
            future_date = now + timedelta(days=d)
            future_retention = math.exp(-BASE_DECAY_RATE * (item["days_since_practice"] + d))
            future_score = item["current_score"] * future_retention
            daily_forecast.append({
                "date": future_date.date().isoformat(),
                "retention": round(max(MIN_RETENTION, future_retention), 3),
                "score": round(max(0, future_score), 1),
            })

        forecast.append({
            "dimension": item["dimension"],
            "current_score": item["current_score"],
            "forecast": daily_forecast,
        })

    return forecast
