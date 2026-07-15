from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.events import event_bus, EventType
from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus, ChallengeCategory, Difficulty
from app.schemas.challenge import ChallengeResponse, ChallengeDetail, AttemptResponse, AttemptSubmit
from app.ai.evaluation_engine import evaluate_answer_ai
from app.services.scoring import update_user_scores

router = APIRouter()


@router.get("", response_model=list[ChallengeResponse])
async def list_challenges(
    category: str | None = None,
    difficulty: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    query = select(Challenge).where(Challenge.is_active == True)
    if category:
        query = query.where(Challenge.category == category)
    if difficulty:
        query = query.where(Challenge.difficulty == difficulty)
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/daily", response_model=list[ChallengeResponse])
async def daily_challenges(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Challenge)
        .where(Challenge.is_active == True)
        .order_by(func.random())
        .limit(3)
    )
    return result.scalars().all()


@router.get("/{challenge_id}", response_model=ChallengeDetail)
async def get_challenge(challenge_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Challenge).where(Challenge.id == challenge_id))
    challenge = result.scalar_one_or_none()
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found")
    return challenge


@router.post("/{challenge_id}/start", response_model=AttemptResponse)
async def start_challenge(
    challenge_id: str,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await db.execute(select(Challenge).where(Challenge.id == challenge_id))
    challenge = result.scalar_one_or_none()
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found")

    existing = await db.execute(
        select(ChallengeAttempt).where(
            ChallengeAttempt.user_id == user.id,
            ChallengeAttempt.challenge_id == challenge_id,
            ChallengeAttempt.status == AttemptStatus.in_progress,
        )
    )
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Challenge already in progress")

    attempt = ChallengeAttempt(user_id=user.id, challenge_id=challenge_id)
    db.add(attempt)
    await db.flush()

    await event_bus.publish(EventType.CHALLENGE_STARTED, {
        "user_id": user.id,
        "challenge_id": challenge_id,
        "attempt_id": attempt.id,
    })

    return attempt


@router.post("/attempts/{attempt_id}/submit", response_model=AttemptResponse)
async def submit_attempt(
    attempt_id: str,
    data: AttemptSubmit,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(ChallengeAttempt).where(
            ChallengeAttempt.id == attempt_id, ChallengeAttempt.user_id == user.id
        )
    )
    attempt = result.scalar_one_or_none()
    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found")
    if attempt.status != AttemptStatus.in_progress:
        raise HTTPException(status_code=400, detail="Attempt already submitted")

    challenge_result = await db.execute(select(Challenge).where(Challenge.id == attempt.challenge_id))
    challenge = challenge_result.scalar_one_or_none()

    time_taken = int((datetime.now(timezone.utc) - attempt.started_at).total_seconds())

    evaluation = await evaluate_answer_ai(
        db=db,
        answer=data.answer,
        challenge=challenge,
        time_taken=time_taken,
        time_limit=challenge.time_limit_seconds,
    )

    attempt.answer = data.answer
    attempt.time_taken_seconds = time_taken
    attempt.accuracy_score = evaluation["accuracy_score"]
    attempt.originality_score = evaluation["originality_score"]
    attempt.reasoning_score = evaluation["reasoning_score"]
    attempt.speed_score = evaluation["speed_score"]
    attempt.confidence_score = evaluation["confidence_score"]
    attempt.overall_score = evaluation["overall_score"]
    attempt.ai_evaluation = evaluation
    attempt.status = AttemptStatus.evaluated
    attempt.submitted_at = datetime.now(timezone.utc)
    attempt.evaluated_at = datetime.now(timezone.utc)

    await update_user_scores(db, user, attempt)

    # Update cognitive profile
    from app.ai.cognitive_profile import update_profile_after_attempt
    await update_profile_after_attempt(db, user.id, attempt)

    await event_bus.publish(EventType.CHALLENGE_EVALUATED, {
        "user_id": user.id,
        "challenge_id": attempt.challenge_id,
        "attempt_id": attempt.id,
        "overall_score": attempt.overall_score,
        "category": challenge.category.value,
        "difficulty": challenge.difficulty.value,
    })

    return attempt


@router.get("/attempts/{attempt_id}", response_model=AttemptResponse)
async def get_attempt(
    attempt_id: str,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(ChallengeAttempt).where(
            ChallengeAttempt.id == attempt_id,
            ChallengeAttempt.user_id == user.id,
        )
    )
    attempt = result.scalar_one_or_none()
    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found")
    return attempt
