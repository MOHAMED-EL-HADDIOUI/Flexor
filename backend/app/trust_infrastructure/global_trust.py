"""Global Trust Network — Track agents, organizations, knowledge, decisions."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class TrustEntry:
    entity_id: str
    entity_type: str
    trust_score: float = 0.5
    interactions: int = 0
    last_updated: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class GlobalTrustNetwork:
    def __init__(self):
        self._entries: dict[str, TrustEntry] = {}
        self._trust_relationships: list[dict] = []

    def register_entity(self, entity_id: str, entity_type: str, initial_trust: float = 0.5) -> TrustEntry:
        entry = TrustEntry(entity_id=entity_id, entity_type=entity_type, trust_score=initial_trust)
        self._entries[entity_id] = entry
        return entry

    def update_trust(self, entity_id: str, trust_delta: float):
        entry = self._entries.get(entity_id)
        if entry:
            entry.trust_score = max(0, min(1, entry.trust_score + trust_delta))
            entry.interactions += 1
            entry.last_updated = datetime.now(timezone.utc)

    def add_relationship(self, entity1: str, entity2: str, relationship_type: str, trust_level: float):
        self._trust_relationships.append({
            "entity1": entity1,
            "entity2": entity2,
            "type": relationship_type,
            "trust_level": trust_level,
        })

    def get_trust(self, entity_id: str) -> dict | None:
        entry = self._entries.get(entity_id)
        if not entry:
            return None
        return {"entity_id": entry.entity_id, "type": entry.entity_type, "trust_score": round(entry.trust_score, 3), "interactions": entry.interactions}

    def get_top_trusted(self, entity_type: str | None = None, limit: int = 10) -> list[dict]:
        entries = list(self._entries.values())
        if entity_type:
            entries = [e for e in entries if e.entity_type == entity_type]
        entries.sort(key=lambda e: e.trust_score, reverse=True)
        return [{"entity_id": e.entity_id, "type": e.entity_type, "trust": round(e.trust_score, 3)} for e in entries[:limit]]

    def get_network_stats(self) -> dict:
        types = {}
        for e in self._entries.values():
            types[e.entity_type] = types.get(e.entity_type, 0) + 1
        return {"total_entities": len(self._entries), "total_relationships": len(self._trust_relationships), "by_type": types}
