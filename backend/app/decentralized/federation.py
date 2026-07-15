"""Intelligence Federation — Independent intelligence nodes, federated learning, distributed knowledge."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class FederatedNode:
    id: str
    name: str
    region: str
    capabilities: list[str]
    trust_score: float = 0.5
    status: str = "active"
    registered_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceFederation:
    def __init__(self):
        self._nodes: dict[str, FederatedNode] = {}
        self._knowledge_shares: list[dict] = []
        self._counter = 0

    def register_node(self, name: str, region: str, capabilities: list[str]) -> FederatedNode:
        self._counter += 1
        node = FederatedNode(id=f"fnode_{self._counter}", name=name, region=region, capabilities=capabilities)
        self._nodes[node.id] = node
        return node

    def discover_nodes(self, capabilities: list[str] | None = None, region: str | None = None) -> list[dict]:
        nodes = list(self._nodes.values())
        if capabilities:
            nodes = [n for n in nodes if any(c in n.capabilities for c in capabilities)]
        if region:
            nodes = [n for n in nodes if n.region == region]
        return [{"id": n.id, "name": n.name, "region": n.region, "trust": n.trust_score} for n in nodes]

    async def share_knowledge(self, source_node: str, knowledge: dict, target_nodes: list[str]) -> dict:
        shared = 0
        for target_id in target_nodes:
            if target_id in self._nodes:
                self._knowledge_shares.append({
                    "source": source_node,
                    "target": target_id,
                    "knowledge": knowledge,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                })
                shared += 1
        return {"shared_with": shared, "total_nodes": len(target_nodes)}

    def update_trust(self, node_id: str, trust_delta: float):
        node = self._nodes.get(node_id)
        if node:
            node.trust_score = max(0, min(1, node.trust_score + trust_delta))

    def get_federation_stats(self) -> dict:
        regions = {}
        for node in self._nodes.values():
            regions[node.region] = regions.get(node.region, 0) + 1
        return {
            "total_nodes": len(self._nodes),
            "active_nodes": len([n for n in self._nodes.values() if n.status == "active"]),
            "knowledge_shares": len(self._knowledge_shares),
            "regions": regions,
        }

    def list_nodes(self) -> list[dict]:
        return [{"id": n.id, "name": n.name, "region": n.region, "trust": round(n.trust_score, 2), "status": n.status} for n in self._nodes.values()]
