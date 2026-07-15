"""Coach Domain — Business logic for AI coaching."""
from sqlalchemy.ext.asyncio import AsyncSession
from app.ai.coach_engine import chat_with_coach, create_conversation, add_message, get_history, get_recent_conversations
from app.core.events import event_bus, EventType


class CoachService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def send_message(self, message: str, user_context: dict | None = None):
        result = await chat_with_coach(message, user_context=user_context)
        await event_bus.publish(EventType.COACH_MESSAGE_SENT, {"message": message[:100]})
        return result

    async def create_conversation(self, user_id: str, title: str = "New Conversation"):
        return await create_conversation(self.db, user_id, title)

    async def get_conversations(self, user_id: str):
        return await get_recent_conversations(self.db, user_id)

    async def get_messages(self, conversation_id: str):
        return await get_history(self.db, conversation_id)

    async def send_conversation_message(self, conversation_id: str, message: str):
        history = await get_history(self.db, conversation_id)
        await add_message(self.db, conversation_id, "user", message)
        result = await chat_with_coach(message, conversation_history=history)
        await add_message(self.db, conversation_id, "coach", result["response"])
        await self.db.commit()
        return result
