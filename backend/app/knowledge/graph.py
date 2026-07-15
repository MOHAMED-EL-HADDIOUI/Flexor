"""Knowledge Graph — Personal knowledge graph connecting skills, challenges, and learning."""
from dataclasses import dataclass, field
from typing import Any
from datetime import datetime, timezone


@dataclass
class Node:
    id: str
    type: str  # skill, challenge, project, mistake, strength, weakness, learning_path, ai_interaction
    label: str
    properties: dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Edge:
    source: str
    target: str
    type: str  # improved, forgot, practiced, related, recommended
    weight: float = 1.0
    properties: dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class KnowledgeGraph:
    def __init__(self):
        self._nodes: dict[str, Node] = {}
        self._edges: list[Edge] = []
        self._adjacency: dict[str, list[str]] = {}

    def add_node(self, node: Node):
        self._nodes[node.id] = node
        if node.id not in self._adjacency:
            self._adjacency[node.id] = []

    def add_edge(self, edge: Edge):
        self._edges.append(edge)
        if edge.source not in self._adjacency:
            self._adjacency[edge.source] = []
        self._adjacency[edge.source].append(edge.target)

    def get_node(self, node_id: str) -> Node | None:
        return self._nodes.get(node_id)

    def get_neighbors(self, node_id: str, edge_type: str | None = None) -> list[Node]:
        neighbors = []
        for edge in self._edges:
            if edge.source == node_id:
                if edge_type is None or edge.type == edge_type:
                    neighbor = self._nodes.get(edge.target)
                    if neighbor:
                        neighbors.append(neighbor)
        return neighbors

    def get_nodes_by_type(self, node_type: str) -> list[Node]:
        return [n for n in self._nodes.values() if n.type == node_type]

    def get_edges_by_type(self, edge_type: str) -> list[Edge]:
        return [e for e in self._edges if e.type == edge_type]

    def find_path(self, start: str, end: str, max_depth: int = 5) -> list[Node] | None:
        if start not in self._nodes or end not in self._nodes:
            return None
        visited = set()
        queue = [(start, [start])]
        while queue:
            current, path = queue.pop(0)
            if current == end:
                return [self._nodes[n] for n in path]
            if len(path) > max_depth:
                continue
            visited.add(current)
            for edge in self._edges:
                if edge.source == current and edge.target not in visited:
                    queue.append((edge.target, path + [edge.target]))
        return None

    def get_stats(self) -> dict:
        node_types = {}
        for node in self._nodes.values():
            node_types[node.type] = node_types.get(node.type, 0) + 1
        edge_types = {}
        for edge in self._edges:
            edge_types[edge.type] = edge_types.get(edge.type, 0) + 1
        return {
            "total_nodes": len(self._nodes),
            "total_edges": len(self._edges),
            "node_types": node_types,
            "edge_types": edge_types,
        }

    def to_dict(self) -> dict:
        return {
            "nodes": [{"id": n.id, "type": n.type, "label": n.label, "properties": n.properties} for n in self._nodes.values()],
            "edges": [{"source": e.source, "target": e.target, "type": e.type, "weight": e.weight} for e in self._edges],
        }

    def sync_from_profile(self, profile_data: dict, dimension_scores: dict):
        for dim, data in dimension_scores.items():
            node_id = f"skill:{dim}"
            node_type = "strength" if data["score"] >= 70 else "weakness" if data["score"] < 40 else "skill"
            self.add_node(Node(id=node_id, type=node_type, label=dim.replace("_", " ").title(), properties={"score": data["score"], "trend": data.get("trend", "stable")}))

        for dim, data in dimension_scores.items():
            if data.get("trend") == "improving":
                self.add_edge(Edge(source=f"skill:{dim}", target=f"skill:{dim}", type="improved", weight=data.get("improvement_rate", 0)))
