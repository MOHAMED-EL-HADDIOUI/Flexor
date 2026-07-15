"""Research Network — Connect researchers, AI scientists, knowledge sources."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ResearchNode:
    id: str
    name: str
    node_type: str  # researcher, ai_scientist, knowledge_source
    expertise: list[str]
    reputation: float = 0.5
    status: str = "active"


class ResearchNetwork:
    def __init__(self):
        self._nodes: dict[str, ResearchNode] = {}
        self._collaborations: list[dict] = []
        self._counter = 0

    def register_node(self, name: str, node_type: str, expertise: list[str]) -> ResearchNode:
        self._counter += 1
        node = ResearchNode(id=f"rn_{self._counter}", name=name, node_type=node_type, expertise=expertise)
        self._nodes[node.id] = node
        return node

    def find_researchers(self, expertise: str | None = None) -> list[dict]:
        nodes = [n for n in self._nodes.values() if n.node_type == "researcher" and n.status == "active"]
        if expertise:
            nodes = [n for n in nodes if expertise in n.expertise]
        return [{"id": n.id, "name": n.name, "expertise": n.expertise, "reputation": round(n.reputation, 2)} for n in nodes]

    async def connect_nodes(self, node_ids: list[str], topic: str) -> dict:
        connections = []
        for i, n1 in enumerate(node_ids):
            for n2 in node_ids[i+1:]:
                connections.append({"node1": n1, "node2": n2, "topic": topic})
                self._collaborations.append({"nodes": [n1, n2], "topic": topic, "timestamp": datetime.now(timezone.utc).isoformat()})

        return {"connections_formed": len(connections), "topic": topic}

    def get_network_stats(self) -> dict:
        types = {}
        for n in self._nodes.values():
            types[n.node_type] = types.get(n.node_type, 0) + 1
        return {"total_nodes": len(self._nodes), "by_type": types, "collaborations": len(self._collaborations)}

    def list_nodes(self) -> list[dict]:
        return [{"id": n.id, "name": n.name, "type": n.node_type, "expertise": n.expertise} for n in self._nodes.values()]
