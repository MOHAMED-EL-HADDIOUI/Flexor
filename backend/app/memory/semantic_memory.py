"""Semantic Memory — Store concepts, skills, knowledge relationships."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Concept:
    id: str
    name: str
    category: str
    definition: str = ""
    relationships: list[str] = field(default_factory=list)
    properties: dict[str, Any] = field(default_factory=dict)


class SemanticMemory:
    def __init__(self):
        self._concepts: dict[str, Concept] = {}
        self._counter = 0

    def store_concept(self, name: str, category: str, definition: str = "", relationships: list[str] | None = None, properties: dict | None = None):
        self._counter += 1
        concept = Concept(
            id=f"concept_{self._counter}",
            name=name,
            category=category,
            definition=definition,
            relationships=relationships or [],
            properties=properties or {},
        )
        self._concepts[concept.id] = concept
        return concept

    def get_concept(self, concept_id: str) -> Concept | None:
        return self._concepts.get(concept_id)

    def find_concepts(self, category: str | None = None, query: str | None = None) -> list[dict]:
        concepts = list(self._concepts.values())
        if category:
            concepts = [c for c in concepts if c.category == category]
        if query:
            query_lower = query.lower()
            concepts = [c for c in concepts if query_lower in c.name.lower() or query_lower in c.definition.lower()]
        return [{"id": c.id, "name": c.name, "category": c.category, "definition": c.definition} for c in concepts]

    def get_relationships(self, concept_id: str) -> list[str]:
        concept = self._concepts.get(concept_id)
        return concept.relationships if concept else []

    def add_relationship(self, concept_id: str, related_id: str):
        concept = self._concepts.get(concept_id)
        if concept and related_id not in concept.relationships:
            concept.relationships.append(related_id)

    def get_stats(self) -> dict:
        categories = {}
        for c in self._concepts.values():
            categories[c.category] = categories.get(c.category, 0) + 1
        return {"total_concepts": len(self._concepts), "by_category": categories}
