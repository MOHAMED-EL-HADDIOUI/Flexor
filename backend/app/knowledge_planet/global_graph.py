"""Global Knowledge Graph — Connect scientific, organizational, human expertise, AI discoveries."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class KnowledgeNode:
    id: str
    name: str
    source: str  # scientific, organizational, human, ai
    content: dict[str, Any] = field(default_factory=dict)
    connections: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class GlobalKnowledgeGraph:
    def __init__(self):
        self._nodes: dict[str, KnowledgeNode] = {}
        self._edges: list[dict] = []
        self._counter = 0

    def add_knowledge(self, name: str, source: str, content: dict | None = None) -> KnowledgeNode:
        self._counter += 1
        node = KnowledgeNode(id=f"gkn_{self._counter}", name=name, source=source, content=content or {})
        self._nodes[node.id] = node
        return node

    def connect_nodes(self, source_id: str, target_id: str, relationship: str):
        if source_id in self._nodes:
            self._nodes[source_id].connections.append(target_id)
        self._edges.append({"source": source_id, "target": target_id, "relationship": relationship})

    def search_knowledge(self, query: str | None = None, source: str | None = None) -> list[dict]:
        nodes = list(self._nodes.values())
        if query:
            query_lower = query.lower()
            nodes = [n for n in nodes if query_lower in n.name.lower() or query_lower in str(n.content).lower()]
        if source:
            nodes = [n for n in nodes if n.source == source]
        return [{"id": n.id, "name": n.name, "source": n.source, "connections": len(n.connections)} for n in nodes]

    def get_node(self, node_id: str) -> dict | None:
        node = self._nodes.get(node_id)
        if not node:
            return None
        return {"id": node.id, "name": node.name, "source": node.source, "connections": node.connections}

    def get_graph_stats(self) -> dict:
        sources = {}
        for n in self._nodes.values():
            sources[n.source] = sources.get(n.source, 0) + 1
        return {"total_nodes": len(self._nodes), "total_edges": len(self._edges), "by_source": sources}
