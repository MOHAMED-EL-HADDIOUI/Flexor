"""Event Bus — In-memory event messaging for service communication."""
import asyncio
import logging
from collections import defaultdict
from datetime import datetime, timezone
from typing import Callable, Any

logger = logging.getLogger(__name__)


class EventBus:
    def __init__(self):
        self._handlers: dict[str, list[Callable]] = defaultdict(list)
        self._history: list[dict] = []
        self._max_history = 1000

    def subscribe(self, event_type: str, handler: Callable):
        self._handlers[event_type].append(handler)
        logger.debug(f"Subscribed to {event_type}")

    def unsubscribe(self, event_type: str, handler: Callable):
        if event_type in self._handlers:
            self._handlers[event_type] = [h for h in self._handlers[event_type] if h != handler]

    async def publish(self, event_type: str, payload: dict[str, Any]):
        event = {"type": event_type, "payload": payload, "timestamp": datetime.now(timezone.utc).isoformat()}
        self._history.append(event)
        if len(self._history) > self._max_history:
            self._history = self._history[-self._max_history:]

        handlers = self._handlers.get(event_type, [])
        for handler in handlers:
            try:
                if asyncio.iscoroutinefunction(handler):
                    await handler(event)
                else:
                    handler(event)
            except Exception as e:
                logger.error(f"Handler error for {event_type}: {e}")

    def get_history(self, event_type: str | None = None, limit: int = 50) -> list[dict]:
        events = self._history
        if event_type:
            events = [e for e in events if e["type"] == event_type]
        return events[-limit:]


event_bus = EventBus()
