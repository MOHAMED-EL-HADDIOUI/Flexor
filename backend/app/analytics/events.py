"""Analytics Events — Schema for warehouse-ready events."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import uuid


@dataclass
class AnalyticsEvent:
    event_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    event_type: str = ""
    user_id: str = ""
    organization_id: str = ""
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    properties: dict[str, Any] = field(default_factory=dict)
    context: dict[str, Any] = field(default_factory=dict)


class AnalyticsBuffer:
    def __init__(self, max_size: int = 1000):
        self._buffer: list[AnalyticsEvent] = []
        self._max_size = max_size

    def add(self, event: AnalyticsEvent):
        self._buffer.append(event)
        if len(self._buffer) >= self._max_size:
            self.flush()

    def flush(self) -> list[AnalyticsEvent]:
        events = self._buffer.copy()
        self._buffer.clear()
        return events

    def size(self) -> int:
        return len(self._buffer)


analytics_buffer = AnalyticsBuffer()
