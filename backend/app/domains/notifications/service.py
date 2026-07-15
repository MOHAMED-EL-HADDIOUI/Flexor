"""Notification Domain — Business logic for notifications."""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.notification import Notification, NotificationType
from app.core.events import event_bus, EventType


class NotificationService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_notifications(self, user_id: str, limit: int = 50):
        result = await self.db.execute(
            select(Notification).where(Notification.user_id == user_id).order_by(Notification.created_at.desc()).limit(limit)
        )
        return result.scalars().all()

    async def mark_read(self, notification_id: str, user_id: str):
        result = await self.db.execute(select(Notification).where(Notification.id == notification_id, Notification.user_id == user_id))
        notif = result.scalar_one_or_none()
        if notif:
            notif.read = True
            await self.db.flush()
        return notif

    async def create_notification(self, user_id: str, type: NotificationType, title: str, body: str):
        notif = Notification(user_id=user_id, type=type, title=title, body=body)
        self.db.add(notif)
        await self.db.flush()
        await event_bus.publish(EventType.NOTIFICATION_CREATED, {"user_id": user_id, "type": type.value})
        return notif
