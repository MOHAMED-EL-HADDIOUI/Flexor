"""Data Catalog — Data lineage, ownership, classifications."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class DataAsset:
    id: str
    name: str
    asset_type: str
    owner: str
    classification: str = "internal"
    retention_days: int = 365
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DataCatalog:
    def __init__(self):
        self._assets: dict[str, DataAsset] = {}
        self._lineage: list[dict] = []
        self._counter = 0

    def register_asset(self, name: str, asset_type: str, owner: str, classification: str = "internal") -> DataAsset:
        self._counter += 1
        asset = DataAsset(id=f"asset_{self._counter}", name=name, asset_type=asset_type, owner=owner, classification=classification)
        self._assets[asset.id] = asset
        return asset

    def add_lineage(self, source_id: str, target_id: str, relationship: str):
        self._lineage.append({"source": source_id, "target": target_id, "relationship": relationship})

    def get_asset(self, asset_id: str) -> dict | None:
        asset = self._assets.get(asset_id)
        if not asset:
            return None
        return {"id": asset.id, "name": asset.name, "type": asset.asset_type, "owner": asset.owner, "classification": asset.classification}

    def get_lineage(self, asset_id: str) -> list[dict]:
        return [l for l in self._lineage if l["source"] == asset_id or l["target"] == asset_id]

    def list_assets(self, asset_type: str | None = None) -> list[dict]:
        assets = list(self._assets.values())
        if asset_type:
            assets = [a for a in assets if a.asset_type == asset_type]
        return [{"id": a.id, "name": a.name, "type": a.asset_type, "owner": a.owner, "classification": a.classification} for a in assets]

    def get_catalog_stats(self) -> dict:
        types = {}
        for a in self._assets.values():
            types[a.asset_type] = types.get(a.asset_type, 0) + 1
        return {"total_assets": len(self._assets), "by_type": types, "total_lineage": len(self._lineage)}
