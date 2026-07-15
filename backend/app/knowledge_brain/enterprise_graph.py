"""Enterprise Knowledge Graph — Company-wide semantic search, knowledge linking, organizational memory."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class EnterpriseKnowledgeGraph:
    def __init__(self):
        self._nodes: dict[str, dict] = {}
        self._edges: list[dict] = []
        self._counter = 0

    def add_knowledge(self, name: str, category: str, content: dict | None = None) -> str:
        self._counter += 1
        node_id = f"ekn_{self._counter}"
        self._nodes[node_id] = {"id": node_id, "name": name, "category": category, "content": content or {}, "created_at": datetime.now(timezone.utc).isoformat()}
        return node_id

    def link_knowledge(self, source_id: str, target_id: str, relationship: str):
        self._edges.append({"source": source_id, "target": target_id, "relationship": relationship})

    async def semantic_search(self, query: str, limit: int = 10) -> list[dict]:
        query_words = set(query.lower().split())
        results = []
        for node_id, node in self._nodes.items():
            name_words = set(node["name"].lower().split())
            overlap = len(query_words & name_words)
            if overlap > 0:
                results.append({"id": node_id, "name": node["name"], "category": node["category"], "score": overlap / max(len(query_words), 1)})
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]

    async def find_expertise(self, skill: str) -> list[dict]:
        experts = []
        for node_id, node in self._nodes.items():
            if node.get("category") == "expertise" and skill.lower() in node["name"].lower():
                experts.append({"id": node_id, "name": node["name"], "skill": skill})
        return experts

    def get_stats(self) -> dict:
        categories = {}
        for node in self._nodes.values():
            cat = node.get("category", "unknown")
            categories[cat] = categories.get(cat, 0) + 1
        return {"total_nodes": len(self._nodes), "total_edges": len(self._edges), "categories": categories}
