"""Intelligence API endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.ai.cognitive_profile import get_cognitive_profile, get_dimension_summary
from app.ai.challenge_engine import get_adaptive_challenge
from app.ai.scoring_engine import calculate_fitness_score, get_fitness_history
from app.ai.analytics_engine import detect_skill_decay, get_decay_alerts, get_retention_forecast
from app.ai.prediction_engine import get_all_predictions, predict_skill_growth
from app.ai.recommendation_engine import get_learning_paths, generate_recommended_paths, create_learning_path
from app.ai.analytics_engine import generate_weekly_report, generate_monthly_report

router = APIRouter()


@router.get("/profile")
async def cognitive_profile(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get the user's cognitive profile."""
    return await get_cognitive_profile(db, user.id)


@router.get("/dimensions")
async def dimension_summary(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get summary of all cognitive dimensions."""
    return await get_dimension_summary(db, user.id)


@router.get("/next-challenge")
async def next_challenge(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get the next adaptive challenge recommendation."""
    result = await get_adaptive_challenge(db, user.id)
    if not result:
        return {"message": "No challenges available"}
    return result


@router.get("/fitness")
async def fitness_score(
    period: str = "all_time",
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get cognitive fitness score."""
    return await calculate_fitness_score(db, user.id, period)


@router.get("/fitness/history")
async def fitness_history(
    days: int = 30,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get fitness score history."""
    return await get_fitness_history(db, user.id, days)


@router.get("/decay")
async def skill_decay(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get skill decay analysis."""
    return await detect_skill_decay(db, user.id)


@router.get("/decay/alerts")
async def decay_alerts(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get actionable decay alerts."""
    return await get_decay_alerts(db, user.id)


@router.get("/decay/forecast")
async def decay_forecast(
    days: int = 30,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get retention forecast."""
    return await get_retention_forecast(db, user.id, days)


@router.get("/predictions")
async def predictions(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get all predictions."""
    return await get_all_predictions(db, user.id)


@router.get("/predictions/growth/{dimension}")
async def skill_growth(
    dimension: str,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get skill growth prediction for a dimension."""
    return await predict_skill_growth(db, user.id, dimension)


@router.get("/learning-paths")
async def learning_paths(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get user's learning paths."""
    return await get_learning_paths(db, user.id)


@router.get("/learning-paths/recommended")
async def recommended_paths(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Get recommended learning paths."""
    return await generate_recommended_paths(db, user.id)


@router.post("/learning-paths/{template_key}")
async def create_path(
    template_key: str,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Create a new learning path from template."""
    return await create_learning_path(db, user.id, template_key)


@router.get("/reports/weekly")
async def weekly_report(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Generate weekly report."""
    return await generate_weekly_report(db, user.id)


@router.get("/reports/monthly")
async def monthly_report(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Generate monthly report."""
    return await generate_monthly_report(db, user.id)
