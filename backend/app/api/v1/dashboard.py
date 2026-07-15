from datetime import datetime, timezone, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus
from app.models.stats import UserStats
from app.schemas.dashboard import DashboardOverview, RadarData, TrendsResponse, TrendPoint, HeatmapResponse, HeatmapDay

router = APIRouter()


def get_ai_dependence_label(score: float) -> str:
    if score < 25:
        return "Healthy"
    elif score < 50:
        return "Balanced"
    elif score < 75:
        return "Dependent"
    return "Over-Reliant"


@router.get("/overview", response_model=DashboardOverview)
async def dashboard_overview(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    now = datetime.now(timezone.utc)
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    week_start = today_start - timedelta(days=today_start.weekday())

    today_result = await db.execute(
        select(func.count(ChallengeAttempt.id)).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= today_start,
        )
    )
    today_count = today_result.scalar() or 0

    today_score_result = await db.execute(
        select(func.coalesce(func.avg(ChallengeAttempt.overall_score), 0)).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= today_start,
        )
    )
    today_score = today_score_result.scalar() or 0.0

    week_result = await db.execute(
        select(func.count(ChallengeAttempt.id)).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= week_start,
        )
    )
    week_count = week_result.scalar() or 0

    week_score_result = await db.execute(
        select(func.coalesce(func.avg(ChallengeAttempt.overall_score), 0)).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= week_start,
        )
    )
    weekly_score = week_score_result.scalar() or 0.0

    independent_result = await db.execute(
        select(func.count(ChallengeAttempt.id)).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.used_ai_hint == False,
        )
    )
    independent_wins = independent_result.scalar() or 0

    return DashboardOverview(
        cognitive_score=user.cognitive_score,
        level=user.level.value,
        xp=user.xp,
        streak_days=user.streak_days,
        ai_dependence_score=user.ai_dependence_score,
        ai_dependence_label=get_ai_dependence_label(user.ai_dependence_score),
        today_score=today_score,
        weekly_score=weekly_score,
        challenges_completed_today=today_count,
        challenges_completed_week=week_count,
        independent_wins=independent_wins,
    )


@router.get("/radar", response_model=RadarData)
async def radar_data(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(ChallengeAttempt).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
        ).order_by(ChallengeAttempt.evaluated_at.desc()).limit(50)
    )
    attempts = result.scalars().all()

    if not attempts:
        return RadarData(logic=0, writing=0, coding=0, memory=0, decision_making=0, communication=0)

    category_scores: dict[str, list[float]] = {}
    for attempt in attempts:
        challenge_result = await db.execute(select(Challenge).where(Challenge.id == attempt.challenge_id))
        challenge = challenge_result.scalar_one()
        cat = challenge.category.value
        if cat not in category_scores:
            category_scores[cat] = []
        category_scores[cat].append(attempt.overall_score or 0)

    def avg(scores: list[float]) -> float:
        return round(sum(scores) / len(scores), 1) if scores else 0

    return RadarData(
        logic=avg(category_scores.get("critical_thinking", []) + category_scores.get("decision", [])),
        writing=avg(category_scores.get("writing", [])),
        coding=avg(category_scores.get("coding", []) + category_scores.get("bug_fixing", [])),
        memory=avg(category_scores.get("memory", [])),
        decision_making=avg(category_scores.get("decision", []) + category_scores.get("system_design", [])),
        communication=avg(category_scores.get("communication", []) + category_scores.get("presentation", [])),
    )


@router.get("/trends", response_model=TrendsResponse)
async def trends(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    now = datetime.now(timezone.utc)
    weekly_points = []
    monthly_points = []

    for i in range(6, -1, -1):
        day = (now - timedelta(days=i)).date()
        day_start = datetime.combine(day, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)

        result = await db.execute(
            select(
                func.coalesce(func.avg(ChallengeAttempt.overall_score), 0),
                func.count(ChallengeAttempt.id),
            ).where(
                ChallengeAttempt.user_id == user.id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
                ChallengeAttempt.evaluated_at >= day_start,
                ChallengeAttempt.evaluated_at < day_end,
            )
        )
        row = result.one()
        weekly_points.append(TrendPoint(date=day.isoformat(), score=round(row[0], 1), challenges=row[1]))

    for i in range(29, -1, -1):
        day = (now - timedelta(days=i)).date()
        day_start = datetime.combine(day, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)

        result = await db.execute(
            select(
                func.coalesce(func.avg(ChallengeAttempt.overall_score), 0),
                func.count(ChallengeAttempt.id),
            ).where(
                ChallengeAttempt.user_id == user.id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
                ChallengeAttempt.evaluated_at >= day_start,
                ChallengeAttempt.evaluated_at < day_end,
            )
        )
        row = result.one()
        monthly_points.append(TrendPoint(date=day.isoformat(), score=round(row[0], 1), challenges=row[1]))

    return TrendsResponse(weekly=weekly_points, monthly=monthly_points)


@router.get("/heatmap", response_model=HeatmapResponse)
async def heatmap(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    now = datetime.now(timezone.utc)
    days = []
    total_active = 0

    for i in range(364, -1, -1):
        day = (now - timedelta(days=i)).date()
        day_start = datetime.combine(day, datetime.min.time()).replace(tzinfo=timezone.utc)
        day_end = day_start + timedelta(days=1)

        result = await db.execute(
            select(func.count(ChallengeAttempt.id)).where(
                ChallengeAttempt.user_id == user.id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
                ChallengeAttempt.evaluated_at >= day_start,
                ChallengeAttempt.evaluated_at < day_end,
            )
        )
        count = result.scalar() or 0

        if count > 0:
            total_active += 1

        level = min(count, 4) if count > 0 else 0
        days.append(HeatmapDay(date=day.isoformat(), count=count, level=level))

    temp_streak = 0
    for d in reversed(days):
        if d.count > 0:
            temp_streak += 1
        else:
            break
    current_streak = temp_streak

    longest_streak = 0
    temp_streak = 0
    for d in days:
        if d.count > 0:
            temp_streak += 1
            longest_streak = max(longest_streak, temp_streak)
        else:
            temp_streak = 0

    return HeatmapResponse(
        data=days,
        total_active_days=total_active,
        current_streak=current_streak,
        longest_streak=longest_streak,
    )
