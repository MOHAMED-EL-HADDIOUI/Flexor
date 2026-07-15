"""Innovation Network — Connect researchers, entrepreneurs, AI agents, organizations."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class InnovationNode:
    id: str
    name: str
    node_type: str  # researcher, entrepreneur, agent, organization
    expertise: list[str]
    status: str = "active"


class InnovationNetwork:
    def __init__(self):
        self._nodes: dict[str, InnovationNode] = {}
        self._connections: list[dict] = []
        self._counter = 0

    def add_node(self, name: str, node_type: str, expertise: list[str]) -> InnovationNode:
        self._counter += 1
        node = InnovationNode(id=f"in_{self._counter}", name=name, node_type=node_type, expertise=expertise)
        self._nodes[node.id] = node
        return node

    def connect_nodes(self, node_id1: str, node_id2: str, relationship: str):
        self._connections.append({"node1": node_id1, "node2": node_id2, "relationship": relationship})

    async def find_innovators(self, expertise: str | None = None) -> list[dict]:
        nodes = [n for n in self._nodes.values() if n.status == "active"]
        if expertise:
            nodes = [n for n in nodes if expertise in n.expertise]
        return [{"id": n.id, "name": n.name, "type": n.node_type, "expertise": n.expertise} for n in nodes]

    def get_network_stats(self) -> dict:
        types = {}
        for n in self._nodes.values():
            types[n.node_type] = types.get(n.node_type, 0) + 1
        return {"total_nodes": len(self._nodes), "total_connections": len(self._connections), "by_type": types}

    def list_nodes(self) -> list[dict]:
        return [{"id": n.id, "name": n.name, "type": n.node_type, "expertise": len(n.expertise)} for n in self._nodes.values()]
