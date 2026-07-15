"""Conversation persistence for AI Coach."""
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, Column, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class Conversation(Base):
    __tablename__ = "conversations"
    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    title = Column(String(255), default="New Conversation")
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))


class ConversationMessage(Base):
    __tablename__ = "conversation_messages"
    id = Column(String(36), primary_key=True)
    conversation_id = Column(String(36), ForeignKey("conversations.id"), nullable=False)
    role = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    extra_data = Column("metadata", JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))


async def create_conversation(db: AsyncSession, user_id: str, title: str = "New Conversation") -> Conversation:
    import uuid
    conv = Conversation(id=str(uuid.uuid4()), user_id=user_id, title=title)
    db.add(conv)
    await db.flush()
    return conv


async def add_message(db: AsyncSession, conversation_id: str, role: str, content: str, metadata: dict | None = None) -> ConversationMessage:
    import uuid
    msg = ConversationMessage(id=str(uuid.uuid4()), conversation_id=conversation_id, role=role, content=content, metadata=metadata)
    db.add(msg)
    await db.flush()
    return msg


async def get_history(db: AsyncSession, conversation_id: str, limit: int = 50) -> list[dict]:
    result = await db.execute(
        select(ConversationMessage)
        .where(ConversationMessage.conversation_id == conversation_id)
        .order_by(ConversationMessage.created_at.asc())
        .limit(limit)
    )
    messages = result.scalars().all()
    return [{"role": m.role, "content": m.content} for m in messages]


async def get_recent_conversations(db: AsyncSession, user_id: str, limit: int = 10) -> list[dict]:
    result = await db.execute(
        select(Conversation)
        .where(Conversation.user_id == user_id)
        .order_by(Conversation.updated_at.desc())
        .limit(limit)
    )
    convs = result.scalars().all()
    return [{"id": c.id, "title": c.title, "created_at": c.created_at.isoformat(), "updated_at": c.updated_at.isoformat()} for c in convs]
