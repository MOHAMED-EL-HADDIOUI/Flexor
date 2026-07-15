"""Internal Event Bus — Decouple services via publish/subscribe."""
import logging
from enum import Enum
from typing import Any, Callable, Awaitable
from dataclasses import dataclass, field
from datetime import datetime, timezone
import uuid

logger = logging.getLogger(__name__)


class EventType(str, Enum):
    CHALLENGE_STARTED = "challenge.started"
    CHALLENGE_COMPLETED = "challenge.completed"
    CHALLENGE_EVALUATED = "challenge.evaluated"
    SCORE_UPDATED = "score.updated"
    ACHIEVEMENT_UNLOCKED = "achievement.unlocked"
    PROFILE_UPDATED = "profile.updated"
    LEARNING_PATH_COMPLETED = "learning_path.completed"
    PREDICTION_GENERATED = "prediction.generated"
    NOTIFICATION_CREATED = "notification.created"
    USER_REGISTERED = "user.registered"
    ORGANIZATION_CREATED = "organization.created"
    COACH_MESSAGE_SENT = "coach.message_sent"


@dataclass
class Event:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    type: EventType = EventType.CHALLENGE_STARTED
    payload: dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    source: str = "system"


EventHandler = Callable[[Event], Awaitable[None]]


class EventBus:
    """In-memory event bus with publish/subscribe pattern."""

    def __init__(self):
        self._handlers: dict[EventType, list[EventHandler]] = {}
        self._history: list[Event] = []
        self._max_history = 1000

    def subscribe(self, event_type: EventType, handler: EventHandler):
        """Subscribe a handler to an event type."""
        if event_type not in self._handlers:
            self._handlers[event_type] = []
        self._handlers[event_type].append(handler)
        logger.debug(f"Subscribed {handler.__name__} to {event_type.value}")

    def unsubscribe(self, event_type: EventType, handler: EventHandler):
        """Unsubscribe a handler from an event type."""
        if event_type in self._handlers:
            self._handlers[event_type] = [h for h in self._handlers[event_type] if h != handler]

    async def publish(self, event_type: EventType, payload: dict[str, Any], source: str = "system"):
        """Publish an event to all subscribed handlers."""
        event = Event(type=event_type, payload=payload, source=source)

        # Store in history
        self._history.append(event)
        if len(self._history) > self._max_history:
            self._history = self._history[-self._max_history:]

        # Notify handlers
        handlers = self._handlers.get(event_type, [])
        if not handlers:
            logger.debug(f"No handlers for {event_type.value}")
            return

        logger.info(f"Publishing {event_type.value} to {len(handlers)} handlers")
        for handler in handlers:
            try:
                await handler(event)
            except Exception as e:
                logger.error(f"Handler {handler.__name__} failed for {event_type.value}: {e}")

    def get_history(self, event_type: EventType | None = None, limit: int = 50) -> list[Event]:
        """Get event history, optionally filtered by type."""
        events = self._history
        if event_type:
            events = [e for e in events if e.type == event_type]
        return events[-limit:]


# Global event bus instance
event_bus = EventBus()
