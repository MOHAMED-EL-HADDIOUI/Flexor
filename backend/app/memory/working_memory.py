"""Working Memory — Short-term context buffer."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class WorkingMemoryItem:
    content: Any
    category: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    importance: float = 0.5


class WorkingMemory:
    def __init__(self, max_items: int = 50):
        self._items: list[WorkingMemoryItem] = []
        self._max_items = max_items

    def store(self, content: Any, category: str, importance: float = 0.5):
        item = WorkingMemoryItem(content=content, category=category, importance=importance)
        self._items.append(item)
        if len(self._items) > self._max_items:
            self._items.sort(key=lambda i: i.importance)
            self._items.pop(0)

    def retrieve(self, category: str | None = None, limit: int = 10) -> list:
        items = self._items
        if category:
            items = [i for i in items if i.category == category]
        items.sort(key=lambda i: i.timestamp, reverse=True)
        return [{"content": i.content, "category": i.category, "importance": i.importance} for i in items[:limit]]

    def clear(self):
        self._items.clear()

    def get_stats(self) -> dict:
        categories = {}
        for item in self._items:
            categories[item.category] = categories.get(item.category, 0) + 1
        return {"total_items": len(self._items), "categories": categories}
