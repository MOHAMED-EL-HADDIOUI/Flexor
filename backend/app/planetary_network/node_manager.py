"""Intelligence Node Manager — Manage users, organizations, AI agents, knowledge sources."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class IntelligenceNode:
    id: str
    name: str
    node_type: str
    metadata: dict[str, Any] = field(default_factory=dict)
    status: str = "active"
    registered_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceNodeManager:
    def __init__(self):
        self._nodes: dict[str, IntelligenceNode] = {}
        self._counter = 0

    def register_node(self, name: str, node_type: str, metadata: dict | None = None) -> IntelligenceNode:
        self._counter += 1
        node = IntelligenceNode(id=f"node_{self._counter}", name=name, node_type=node_type, metadata=metadata or {})
        self._nodes[node.id] = node
        return node

    def get_node(self, node_id: str) -> IntelligenceNode | None:
        return self._nodes.get(node_id)

    def update_status(self, node_id: str, status: str):
        node = self._nodes.get(node_id)
        if node:
            node.status = status

    def list_nodes(self, node_type: str | None = None) -> list[dict]:
        nodes = list(self._nodes.values())
        if node_type:
            nodes = [n for n in nodes if n.node_type == node_type]
        return [{"id": n.id, "name": n.name, "type": n.node_type, "status": n.status} for n in nodes]

    def get_stats(self) -> dict:
        types = {}
        for n in self._nodes.values():
            types[n.node_type] = types.get(n.node_type, 0) + 1
        return {"total_nodes": len(self._nodes), "by_type": types}
