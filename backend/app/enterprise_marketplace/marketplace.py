"""Enterprise Marketplace — Reusable workflows, agents, organization templates."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class EnterpriseAsset:
    id: str
    name: str
    asset_type: str  # workflow, agent, connector, template
    organization: str
    description: str
    verified: bool = False
    rating: float = 0.0
    downloads: int = 0
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class EnterpriseMarketplace:
    def __init__(self):
        self._assets: dict[str, EnterpriseAsset] = {}
        self._counter = 0

    async def publish_asset(self, name: str, asset_type: str, organization: str, description: str) -> dict:
        self._counter += 1
        asset = EnterpriseAsset(id=f"ent_{self._counter}", name=name, asset_type=asset_type, organization=organization, description=description)
        self._assets[asset.id] = asset
        return {"asset_id": asset.id, "name": name, "type": asset_type}

    async def install_asset(self, asset_id: str) -> dict:
        asset = self._assets.get(asset_id)
        if not asset:
            return {"error": "Asset not found"}
        asset.downloads += 1
        return {"asset_id": asset_id, "installed": True}

    async def verify_asset(self, asset_id: str) -> dict:
        asset = self._assets.get(asset_id)
        if not asset:
            return {"error": "Asset not found"}
        asset.verified = True
        return {"asset_id": asset_id, "verified": True}

    def search_assets(self, query: str | None = None, asset_type: str | None = None) -> list[dict]:
        assets = list(self._assets.values())
        if query:
            query_lower = query.lower()
            assets = [a for a in assets if query_lower in a.name.lower() or query_lower in a.description.lower()]
        if asset_type:
            assets = [a for a in assets if a.asset_type == asset_type]
        return [{"id": a.id, "name": a.name, "type": a.asset_type, "org": a.organization, "verified": a.verified, "downloads": a.downloads} for a in assets]

    def get_popular(self, limit: int = 10) -> list[dict]:
        sorted_assets = sorted(self._assets.values(), key=lambda a: a.downloads, reverse=True)
        return [{"id": a.id, "name": a.name, "type": a.asset_type, "downloads": a.downloads} for a in sorted_assets[:limit]]
