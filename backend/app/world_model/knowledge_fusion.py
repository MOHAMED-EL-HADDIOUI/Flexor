"""Knowledge Fusion Engine — Combine user, research, educational, organizational knowledge."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class KnowledgeEntity:
    id: str
    name: str
    source: str  # user, research, educational, organizational
    content: dict[str, Any]
    confidence: float = 0.8
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class KnowledgeFusionEngine:
    def __init__(self):
        self._entities: dict[str, KnowledgeEntity] = {}
        self._relationships: list[dict] = []
        self._counter = 0

    def add_knowledge(self, name: str, source: str, content: dict[str, Any], confidence: float = 0.8) -> KnowledgeEntity:
        self._counter += 1
        entity = KnowledgeEntity(id=f"ke_{self._counter}", name=name, source=source, content=content, confidence=confidence)
        self._entities[entity.id] = entity
        return entity

    def fuse_knowledge(self, entity_ids: list[str]) -> dict:
        entities = [self._entities[eid] for eid in entity_ids if eid in self._entities]
        if not entities:
            return {"error": "No entities found"}

        fused_content = {}
        total_confidence = 0
        for entity in entities:
            for key, value in entity.content.items():
                if key not in fused_content:
                    fused_content[key] = []
                fused_content[key].append({"value": value, "source": entity.source, "confidence": entity.confidence})
            total_confidence += entity.confidence

        avg_confidence = total_confidence / len(entities)

        return {
            "fused_content": fused_content,
            "source_count": len(entities),
            "avg_confidence": round(avg_confidence, 3),
            "sources": list(set(e.source for e in entities)),
        }

    def add_relationship(self, source_id: str, target_id: str, relationship_type: str, weight: float = 1.0):
        self._relationships.append({
            "source": source_id,
            "target": target_id,
            "type": relationship_type,
            "weight": weight,
        })

    def get_entity(self, entity_id: str) -> dict | None:
        entity = self._entities.get(entity_id)
        if not entity:
            return None
        return {"id": entity.id, "name": entity.name, "source": entity.source, "confidence": entity.confidence}

    def search_knowledge(self, query: str | None = None, source: str | None = None) -> list[dict]:
        entities = list(self._entities.values())
        if query:
            query_lower = query.lower()
            entities = [e for e in entities if query_lower in e.name.lower() or query_lower in str(e.content).lower()]
        if source:
            entities = [e for e in entities if e.source == source]
        return [{"id": e.id, "name": e.name, "source": e.source, "confidence": e.confidence} for e in entities]

    def get_stats(self) -> dict:
        sources = {}
        for e in self._entities.values():
            sources[e.source] = sources.get(e.source, 0) + 1
        return {"total_entities": len(self._entities), "total_relationships": len(self._relationships), "by_source": sources}
