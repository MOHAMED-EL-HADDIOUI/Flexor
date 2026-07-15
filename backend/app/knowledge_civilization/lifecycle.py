"""Knowledge Life Cycle — Manage creation, validation, evolution, retirement."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class KnowledgeItem:
    id: str
    title: str
    content: str
    status: str = "draft"  # draft, validated, active, deprecated, retired
    version: int = 1
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    last_updated: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class KnowledgeLifeCycle:
    def __init__(self):
        self._items: dict[str, KnowledgeItem] = {}
        self._history: list[dict] = []
        self._counter = 0

    def create_knowledge(self, title: str, content: str) -> KnowledgeItem:
        self._counter += 1
        item = KnowledgeItem(id=f"ki_{self._counter}", title=title, content=content)
        self._items[item.id] = item
        self._history.append({"action": "created", "item_id": item.id, "timestamp": datetime.now(timezone.utc).isoformat()})
        return item

    def validate_knowledge(self, item_id: str, validator: str) -> dict:
        item = self._items.get(item_id)
        if not item:
            return {"error": "Item not found"}
        item.status = "validated"
        item.last_updated = datetime.now(timezone.utc)
        self._history.append({"action": "validated", "item_id": item_id, "validator": validator, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"status": "validated"}

    def evolve_knowledge(self, item_id: str, new_content: str) -> dict:
        item = self._items.get(item_id)
        if not item:
            return {"error": "Item not found"}
        item.content = new_content
        item.version += 1
        item.last_updated = datetime.now(timezone.utc)
        self._history.append({"action": "evolved", "item_id": item_id, "version": item.version, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"version": item.version}

    def retire_knowledge(self, item_id: str, reason: str) -> dict:
        item = self._items.get(item_id)
        if not item:
            return {"error": "Item not found"}
        item.status = "retired"
        item.last_updated = datetime.now(timezone.utc)
        self._history.append({"action": "retired", "item_id": item_id, "reason": reason, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"status": "retired"}

    def get_active_knowledge(self) -> list[dict]:
        return [{"id": i.id, "title": i.title, "version": i.version, "status": i.status} for i in self._items.values() if i.status == "active"]

    def get_history(self, limit: int = 20) -> list[dict]:
        return self._history[-limit:]
