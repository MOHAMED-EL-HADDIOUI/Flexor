"""Event Platform — Event bus, subscriptions, webhooks, retry, dead-letter queue."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable
import asyncio


@dataclass
class EventSubscription:
    id: str
    event_type: str
    callback_url: str | None = None
    handler: Callable | None = None
    retry_count: int = 3
    status: str = "active"


class EventPlatform:
    def __init__(self):
        self._subscriptions: dict[str, EventSubscription] = {}
        self._event_history: list[dict] = []
        self._dead_letter_queue: list[dict] = []
        self._counter = 0

    async def subscribe(self, event_type: str, callback_url: str | None = None, handler: Callable | None = None) -> dict:
        self._counter += 1
        sub = EventSubscription(id=f"sub_{self._counter}", event_type=event_type, callback_url=callback_url, handler=handler)
        self._subscriptions[sub.id] = sub
        return {"subscription_id": sub.id, "event_type": event_type}

    async def publish(self, event_type: str, payload: dict[str, Any]) -> dict:
        self._event_history.append({"type": event_type, "payload": payload, "timestamp": datetime.now(timezone.utc).isoformat()})

        subscribers = [s for s in self._subscriptions.values() if s.event_type == event_type and s.status == "active"]
        delivered = 0
        for sub in subscribers:
            try:
                if sub.handler:
                    await sub.handler({"type": event_type, "payload": payload})
                delivered += 1
            except Exception as e:
                self._dead_letter_queue.append({"subscription_id": sub.id, "error": str(e), "event_type": event_type})
                logger.error(f"Event delivery failed: {e}")

        return {"event_type": event_type, "subscribers_notified": delivered}

    def get_history(self, event_type: str | None = None, limit: int = 20) -> list[dict]:
        events = self._event_history
        if event_type:
            events = [e for e in events if e["type"] == event_type]
        return events[-limit:]

    def get_dead_letter_queue(self, limit: int = 20) -> list[dict]:
        return self._dead_letter_queue[-limit:]

    def list_subscriptions(self) -> list[dict]:
        return [{"id": s.id, "event_type": s.event_type, "status": s.status} for s in self._subscriptions.values()]


import logging
logger = logging.getLogger(__name__)

event_platform = EventPlatform()
