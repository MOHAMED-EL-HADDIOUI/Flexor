"""Cognitive Asset Manager — Manage AI skills, knowledge assets, agent capabilities."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CognitiveAsset:
    id: str
    name: str
    asset_type: str  # skill, knowledge, capability
    owner: str
    value: float = 0.0
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CognitiveAssetManager:
    def __init__(self):
        self._assets: dict[str, CognitiveAsset] = {}
        self._counter = 0

    def register_asset(self, name: str, asset_type: str, owner: str, value: float = 0.0) -> CognitiveAsset:
        self._counter += 1
        asset = CognitiveAsset(id=f"asset_{self._counter}", name=name, asset_type=asset_type, owner=owner, value=value)
        self._assets[asset.id] = asset
        return asset

    def update_value(self, asset_id: str, value: float):
        asset = self._assets.get(asset_id)
        if asset:
            asset.value = value

    def get_asset(self, asset_id: str) -> dict | None:
        asset = self._assets.get(asset_id)
        if not asset:
            return None
        return {"id": asset.id, "name": asset.name, "type": asset.asset_type, "owner": asset.owner, "value": asset.value}

    def search_assets(self, query: str | None = None, asset_type: str | None = None) -> list[dict]:
        assets = list(self._assets.values())
        if query:
            query_lower = query.lower()
            assets = [a for a in assets if query_lower in a.name.lower()]
        if asset_type:
            assets = [a for a in assets if a.asset_type == asset_type]
        return [{"id": a.id, "name": a.name, "type": a.asset_type, "value": a.value} for a in assets]

    def get_portfolio(self, owner: str) -> dict:
        owner_assets = [a for a in self._assets.values() if a.owner == owner]
        total_value = sum(a.value for a in owner_assets)
        return {"owner": owner, "total_assets": len(owner_assets), "total_value": round(total_value, 2)}

    def get_stats(self) -> dict:
        types = {}
        for a in self._assets.values():
            types[a.asset_type] = types.get(a.asset_type, 0) + 1
        return {"total_assets": len(self._assets), "by_type": types}
