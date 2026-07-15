"""Template Marketplace — Workflow templates, agent templates, sharing, versioning."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class MarketplaceItem:
    id: str
    name: str
    item_type: str  # workflow, agent, template
    author: str
    description: str
    version: str = "1.0"
    rating: float = 0.0
    downloads: int = 0
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class TemplateMarketplace:
    def __init__(self):
        self._items: dict[str, MarketplaceItem] = {}
        self._favorites: dict[str, list[str]] = {}
        self._counter = 0

    async def publish_item(self, name: str, item_type: str, author: str, description: str) -> dict:
        self._counter += 1
        item = MarketplaceItem(id=f"mp_{self._counter}", name=name, item_type=item_type, author=author, description=description)
        self._items[item.id] = item
        return {"item_id": item.id, "name": name, "type": item_type}

    async def install_item(self, item_id: str, user_id: str) -> dict:
        item = self._items.get(item_id)
        if not item:
            return {"error": "Item not found"}
        item.downloads += 1
        return {"item_id": item_id, "installed": True}

    async def rate_item(self, item_id: str, rating: float) -> dict:
        item = self._items.get(item_id)
        if not item:
            return {"error": "Item not found"}
        item.rating = item.rating * 0.8 + rating * 0.2
        return {"item_id": item_id, "rating": round(item.rating, 1)}

    async def add_favorite(self, item_id: str, user_id: str):
        if user_id not in self._favorites:
            self._favorites[user_id] = []
        if item_id not in self._favorites[user_id]:
            self._favorites[user_id].append(item_id)

    def search_items(self, query: str | None = None, item_type: str | None = None) -> list[dict]:
        items = list(self._items.values())
        if query:
            query_lower = query.lower()
            items = [i for i in items if query_lower in i.name.lower() or query_lower in i.description.lower()]
        if item_type:
            items = [i for i in items if i.item_type == item_type]
        return [{"id": i.id, "name": i.name, "type": i.item_type, "rating": round(i.rating, 1), "downloads": i.downloads} for i in items]

    def get_popular(self, limit: int = 10) -> list[dict]:
        sorted_items = sorted(self._items.values(), key=lambda i: i.downloads, reverse=True)
        return [{"id": i.id, "name": i.name, "type": i.item_type, "downloads": i.downloads, "rating": round(i.rating, 1)} for i in sorted_items[:limit]]

    def get_stats(self) -> dict:
        types = {}
        for i in self._items.values():
            types[i.item_type] = types.get(i.item_type, 0) + 1
        return {"total_items": len(self._items), "by_type": types, "total_downloads": sum(i.downloads for i in self._items.values())}
