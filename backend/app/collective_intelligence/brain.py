"""Collective Brain — Combine humans, agents, organizations, knowledge."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CollectiveEntity:
    id: str
    entity_type: str  # human, agent, organization, knowledge
    name: str
    capabilities: list[str]
    contribution_score: float = 0.0


class CollectiveBrain:
    def __init__(self):
        self._entities: dict[str, CollectiveEntity] = {}
        self._connections: list[dict] = []
        self._counter = 0

    def add_entity(self, name: str, entity_type: str, capabilities: list[str]) -> CollectiveEntity:
        self._counter += 1
        entity = CollectiveEntity(id=f"ce_{self._counter}", entity_type=entity_type, name=name, capabilities=capabilities)
        self._entities[entity.id] = entity
        return entity

    def connect_entities(self, entity_id1: str, entity_id2: str, relationship: str):
        self._connections.append({"entity1": entity_id1, "entity2": entity_id2, "relationship": relationship})

    async def solve_problem(self, problem: dict) -> dict:
        required = problem.get("required_capabilities", [])
        contributors = []
        for entity in self._entities.values():
            matched = len(set(required) & set(entity.capabilities))
            if matched > 0:
                contributors.append({"id": entity.id, "name": entity.name, "type": entity.entity_type, "match_score": round(matched / max(len(required), 1), 2)})

        contributors.sort(key=lambda c: c["match_score"], reverse=True)

        return {
            "problem": problem.get("description", ""),
            "contributors": contributors[:5],
            "strategy": "collaborative" if len(contributors) > 3 else "focused",
            "estimated_success": round(min(0.95, len(contributors) * 0.15 + 0.3), 2),
        }

    async def measure_collective_intelligence(self) -> dict:
        total_entities = len(self._entities)
        total_connections = len(self._connections)
        density = total_connections / max(total_entities * (total_entities - 1) / 2, 1)

        return {
            "total_entities": total_entities,
            "total_connections": total_connections,
            "density": round(density, 4),
            "collective_score": round(min(100, density * 1000 + total_entities * 2), 1),
        }

    def list_entities(self, entity_type: str | None = None) -> list[dict]:
        entities = list(self._entities.values())
        if entity_type:
            entities = [e for e in entities if e.entity_type == entity_type]
        return [{"id": e.id, "name": e.name, "type": e.entity_type, "capabilities": len(e.capabilities)} for e in entities]
