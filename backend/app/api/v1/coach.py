from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.schemas.coach import CoachMessage, CoachResponse
from app.ai.coach_engine import chat_with_coach, create_conversation, add_message, get_history, get_recent_conversations

router = APIRouter()


@router.post("/message", response_model=CoachResponse)
async def send_message(
    data: CoachMessage,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await chat_with_coach(data.message)
    return CoachResponse(
        response=result["response"],
        hints=result["hints"],
        follow_up_questions=result["follow_up_questions"],
    )


@router.post("/conversations")
async def create_new_conversation(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    conv = await create_conversation(db, user.id)
    await db.commit()
    return {"id": conv.id, "title": conv.title}


@router.get("/conversations")
async def list_conversations(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return await get_recent_conversations(db, user.id)


@router.get("/conversations/{conversation_id}/messages")
async def get_conversation_messages(
    conversation_id: str,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    history = await get_history(db, conversation_id)
    return {"messages": history}


@router.post("/conversations/{conversation_id}/message", response_model=CoachResponse)
async def send_conversation_message(
    conversation_id: str,
    data: CoachMessage,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    history = await get_history(db, conversation_id)
    await add_message(db, conversation_id, "user", data.message)

    result = await chat_with_coach(data.message, conversation_history=history)
    await add_message(db, conversation_id, "coach", result["response"])
    await db.commit()

    return CoachResponse(
        response=result["response"],
        hints=result["hints"],
        follow_up_questions=result["follow_up_questions"],
    )
