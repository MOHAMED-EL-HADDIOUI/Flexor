"""Marketplace V3 — Plugins, connectors, agents, workflow packs, verified publishers."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class MarketplaceAsset:
    id: str
    name: str
    asset_type: str  # plugin, connector, agent, workflow, template
    author: str
    description: str
    version: str = "1.0.0"
    verified: bool = False
    rating: float = 0.0
    downloads: int = 0
    price: float = 0.0
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class MarketplaceV3:
    def __init__(self):
        self._assets: dict[str, MarketplaceAsset] = {}
        self._publishers: dict[str, dict] = {}
        self._reviews: dict[str, list[dict]] = {}
        self._counter = 0

    async def publish_asset(self, name: str, asset_type: str, author: str, description: str, price: float = 0) -> dict:
        self._counter += 1
        asset = MarketplaceAsset(id=f"asset_{self._counter}", name=name, asset_type=asset_type, author=author, description=description, price=price)
        self._assets[asset.id] = asset
        return {"asset_id": asset.id, "name": name, "type": asset_type, "price": price}

    async def install_asset(self, asset_id: str, user_id: str) -> dict:
        asset = self._assets.get(asset_id)
        if not asset:
            return {"error": "Asset not found"}
        asset.downloads += 1
        return {"asset_id": asset_id, "installed": True, "price": asset.price}

    async def review_asset(self, asset_id: str, user_id: str, rating: float, comment: str = "") -> dict:
        asset = self._assets.get(asset_id)
        if not asset:
            return {"error": "Asset not found"}
        asset.rating = asset.rating * 0.8 + rating * 0.1
        if asset_id not in self._reviews:
            self._reviews[asset_id] = []
        self._reviews[asset_id].append({"user_id": user_id, "rating": rating, "comment": comment, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"asset_id": asset_id, "rating": round(asset.rating, 1)}

    def search_assets(self, query: str | None = None, asset_type: str | None = None) -> list[dict]:
        assets = list(self._assets.values())
        if query:
            query_lower = query.lower()
            assets = [a for a in assets if query_lower in a.name.lower() or query_lower in a.description.lower()]
        if asset_type:
            assets = [a for a in assets if a.asset_type == asset_type]
        return [{"id": a.id, "name": a.name, "type": a.asset_type, "rating": round(a.rating, 1), "downloads": a.downloads, "price": a.price, "verified": a.verified} for a in assets]

    def get_popular(self, limit: int = 10) -> list[dict]:
        sorted_assets = sorted(self._assets.values(), key=lambda a: a.downloads, reverse=True)
        return [{"id": a.id, "name": a.name, "type": a.asset_type, "downloads": a.downloads, "rating": round(a.rating, 1)} for a in sorted_assets[:limit]]

    def get_stats(self) -> dict:
        types = {}
        for a in self._assets.values():
            types[a.asset_type] = types.get(a.asset_type, 0) + 1
        return {"total_assets": len(self._assets), "by_type": types, "total_downloads": sum(a.downloads for a in self._assets.values())}
