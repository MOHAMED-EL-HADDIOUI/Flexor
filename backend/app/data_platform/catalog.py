"""Data Catalog V2 — Dataset discovery, business glossary, ownership, lineage."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Dataset:
    id: str
    name: str
    description: str
    owner: str
    classification: str
    tags: list[str]
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DataCatalogV2:
    def __init__(self):
        self._datasets: dict[str, Dataset] = {}
        self._glossary: dict[str, str] = {}
        self._lineage: list[dict] = []
        self._counter = 0

    def register_dataset(self, name: str, description: str, owner: str, classification: str = "internal", tags: list[str] | None = None) -> dict:
        self._counter += 1
        dataset = Dataset(id=f"ds_{self._counter}", name=name, description=description, owner=owner, classification=classification, tags=tags or [])
        self._datasets[dataset.id] = dataset
        return {"dataset_id": dataset.id, "name": name, "owner": owner}

    def add_to_glossary(self, term: str, definition: str):
        self._glossary[term] = definition

    def add_lineage(self, source_id: str, target_id: str, transformation: str):
        self._lineage.append({"source": source_id, "target": target_id, "transformation": transformation})

    def search_datasets(self, query: str | None = None, tags: list[str] | None = None) -> list[dict]:
        datasets = list(self._datasets.values())
        if query:
            query_lower = query.lower()
            datasets = [d for d in datasets if query_lower in d.name.lower() or query_lower in d.description.lower()]
        if tags:
            datasets = [d for d in datasets if any(t in d.tags for t in tags)]
        return [{"id": d.id, "name": d.name, "owner": d.owner, "classification": d.classification, "tags": d.tags} for d in datasets]

    def get_lineage(self, dataset_id: str) -> list[dict]:
        return [l for l in self._lineage if l["source"] == dataset_id or l["target"] == dataset_id]

    def get_glossary(self, query: str | None = None) -> dict:
        if query:
            return {k: v for k, v in self._glossary.items() if query.lower() in k.lower()}
        return self._glossary

    def get_stats(self) -> dict:
        return {"total_datasets": len(self._datasets), "glossary_terms": len(self._glossary), "lineage_edges": len(self._lineage)}
