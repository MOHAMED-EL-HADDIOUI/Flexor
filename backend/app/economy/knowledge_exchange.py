"""Knowledge Exchange — Knowledge contribution, expertise mapping, reputation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class KnowledgeAsset:
    id: str
    title: str
    contributor_id: str
    category: str
    value_score: float = 0.0
    adoption_count: int = 0
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class KnowledgeExchange:
    def __init__(self):
        self._assets: dict[str, KnowledgeAsset] = {}
        self._reputation: dict[str, float] = {}
        self._counter = 0

    def contribute_knowledge(self, contributor_id: str, title: str, category: str) -> KnowledgeAsset:
        self._counter += 1
        asset = KnowledgeAsset(id=f"ka_{self._counter}", title=title, contributor_id=contributor_id, category=category)
        self._assets[asset.id] = asset
        self._reputation[contributor_id] = self._reputation.get(contributor_id, 0) + 1
        return asset

    def adopt_knowledge(self, asset_id: str, user_id: str):
        asset = self._assets.get(asset_id)
        if asset:
            asset.adoption_count += 1
            asset.value_score = min(100, asset.value_score + 5)

    def get_top_contributors(self, limit: int = 10) -> list[dict]:
        sorted_contributors = sorted(self._reputation.items(), key=lambda x: x[1], reverse=True)
        return [{"user_id": uid, "reputation": rep} for uid, rep in sorted_contributors[:limit]]

    def search_knowledge(self, query: str | None = None, category: str | None = None) -> list[dict]:
        assets = list(self._assets.values())
        if query:
            query_lower = query.lower()
            assets = [a for a in assets if query_lower in a.title.lower()]
        if category:
            assets = [a for a in assets if a.category == category]
        return [{"id": a.id, "title": a.title, "category": a.category, "value": a.value_score, "adoptions": a.adoption_count} for a in assets]

    def get_stats(self) -> dict:
        return {"total_assets": len(self._assets), "total_contributors": len(self._reputation)}
