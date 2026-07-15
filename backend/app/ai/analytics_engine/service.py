"""Analytics Engine - Reports, decay detection, and retention forecasting."""
import math
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus
from app.models.cognitive_profile import CognitiveDimensionScore, CognitiveDimension, SkillDecay
from app.ai.cognitive_profile.service import get_or_create_profile
from app.ai.scoring_engine.service import calculate_fitness_score
from app.ai.prediction_engine.service import get_all_predictions


BASE_DECAY_RATE = 0.05
MIN_RETENTION = 0.2


async def detect_skill_decay(db: AsyncSession, user_id: str) -> list[dict]:
    profile = await get_or_create_profile(db, user_id)
    dims_result = await db.execute(select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id))
    dimensions = {d.dimension: d for d in dims_result.scalars().all()}
    now = datetime.now(timezone.utc)
    decay_items = []

    for dim_enum, dim_score in dimensions.items():
        days_since = (now - dim_score.last_practiced_at).days if dim_score.last_practiced_at else 365
        retention = max(MIN_RETENTION, math.exp(-BASE_DECAY_RATE * days_since))
        predicted = dim_score.score * retention
        if retention < 0.3: priority = 5
        elif retention < 0.5: priority = 4
        elif retention < 0.7: priority = 3
        elif retention < 0.85: priority = 2
        else: priority = 1

        review_date = now + timedelta(days=max(0, int(-math.log(0.7) / BASE_DECAY_RATE - days_since)))
        decay_items.append({"dimension": dim_enum.value, "current_score": round(dim_score.score, 1), "predicted_score": round(predicted, 1), "days_since_practice": days_since, "retention_rate": round(retention, 3), "recommended_review_date": review_date.date().isoformat(), "priority": priority, "trend": dim_score.trend.value})

    decay_items.sort(key=lambda x: (-x["priority"], x["retention_rate"]))

    for item in decay_items:
        result = await db.execute(select(SkillDecay).where(SkillDecay.user_id == user_id, SkillDecay.dimension == CognitiveDimension(item["dimension"])))
        record = result.scalar_one_or_none()
        if not record:
            record = SkillDecay(user_id=user_id, dimension=CognitiveDimension(item["dimension"]))
            db.add(record)
        record.current_score = item["current_score"]
        record.predicted_score = item["predicted_score"]
        record.days_since_practice = item["days_since_practice"]
        record.retention_rate = item["retention_rate"]
        record.decay_rate = BASE_DECAY_RATE
        record.recommended_review_date = datetime.fromisoformat(item["recommended_review_date"]).replace(tzinfo=timezone.utc)
        record.priority = item["priority"]
        record.updated_at = now
    await db.flush()
    return decay_items


async def get_decay_alerts(db: AsyncSession, user_id: str) -> list[dict]:
    decay_items = await detect_skill_decay(db, user_id)
    alerts = []
    for item in decay_items:
        if item["priority"] >= 3:
            alerts.append({"type": "skill_decay", "severity": "warning" if item["priority"] >= 4 else "info", "dimension": item["dimension"].replace("_", " ").title(), "message": f"Your {item['dimension'].replace('_', ' ')} skills may be declining ({item['days_since_practice']} days since practice).", "action": f"Practice {item['dimension'].replace('_', ' ')} challenges", "priority": item["priority"]})
    return alerts


async def get_retention_forecast(db: AsyncSession, user_id: str, days_ahead: int = 30) -> list[dict]:
    decay_items = await detect_skill_decay(db, user_id)
    now = datetime.now(timezone.utc)
    forecast = []
    for item in decay_items:
        daily = []
        for d in range(0, days_ahead + 1, 7):
            future_retention = max(MIN_RETENTION, math.exp(-BASE_DECAY_RATE * (item["days_since_practice"] + d)))
            daily.append({"date": (now + timedelta(days=d)).date().isoformat(), "retention": round(future_retention, 3), "score": round(max(0, item["current_score"] * future_retention), 1)})
        forecast.append({"dimension": item["dimension"], "current_score": item["current_score"], "forecast": daily})
    return forecast


async def generate_weekly_report(db: AsyncSession, user_id: str) -> dict:
    now = datetime.now(timezone.utc)
    week_start = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
    prev_week_start = week_start - timedelta(days=7)

    this_week_result = await db.execute(select(ChallengeAttempt).where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= week_start))
    this_week = this_week_result.scalars().all()
    prev_week_result = await db.execute(select(ChallengeAttempt).where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= prev_week_start, ChallengeAttempt.evaluated_at < week_start))
    prev_week = prev_week_result.scalars().all()

    this_scores = [a.overall_score for a in this_week if a.overall_score]
    prev_scores = [a.overall_score for a in prev_week if a.overall_score]
    avg = sum(this_scores) / len(this_scores) if this_scores else 0
    prev_avg = sum(prev_scores) / len(prev_scores) if prev_scores else avg
    independent = [a for a in this_week if not a.used_ai_hint]

    return {"period": {"start": week_start.date().isoformat(), "end": (week_start + timedelta(days=6)).date().isoformat()}, "summary": {"challenges_completed": len(this_week), "average_score": round(avg, 1), "score_change": round(avg - prev_avg, 1), "independence_rate": round((len(independent) / max(len(this_week), 1)) * 100, 1)}, "highlights": [f"Completed {len(this_week)} challenges this week."]}


async def generate_monthly_report(db: AsyncSession, user_id: str) -> dict:
    now = datetime.now(timezone.utc)
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

    result = await db.execute(select(ChallengeAttempt).where(ChallengeAttempt.user_id == user_id, ChallengeAttempt.status == AttemptStatus.evaluated, ChallengeAttempt.evaluated_at >= month_start))
    attempts = result.scalars().all()
    scores = [a.overall_score for a in attempts if a.overall_score]
    avg = sum(scores) / len(scores) if scores else 0

    fitness = await calculate_fitness_score(db, user_id, "monthly")
    decay = await detect_skill_decay(db, user_id)
    predictions = await get_all_predictions(db, user_id)

    return {"period": {"month": now.strftime("%B %Y"), "start": month_start.date().isoformat()}, "executive_summary": {"total_challenges": len(attempts), "average_score": round(avg, 1), "cognitive_fitness": round(fitness["overall_score"], 1)}, "predictions": predictions, "decay_alerts": [d for d in decay if d["priority"] >= 3][:5]}
