"""Cluster Manager — Distributed execution, multi-node, failover, load balancing."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AgentNode:
    id: str
    name: str
    region: str
    status: str  # active, inactive, draining
    capacity: int = 100
    current_load: int = 0
    last_heartbeat: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ClusterManager:
    def __init__(self):
        self._nodes: dict[str, AgentNode] = {}
        self._heartbeats: dict[str, datetime] = {}
        self._counter = 0

    def register_node(self, name: str, region: str, capacity: int = 100) -> dict:
        self._counter += 1
        node = AgentNode(id=f"node_{self._counter}", name=name, region=region, capacity=capacity)
        self._nodes[node.id] = node
        return {"node_id": node.id, "name": name, "region": region, "capacity": capacity}

    def deregister_node(self, node_id: str):
        node = self._nodes.get(node_id)
        if node:
            node.status = "inactive"

    def heartbeat(self, node_id: str) -> dict:
        node = self._nodes.get(node_id)
        if not node:
            return {"error": "Node not found"}
        node.last_heartbeat = datetime.now(timezone.utc)
        node.status = "active"
        return {"node_id": node_id, "status": "active"}

    def get_healthy_nodes(self) -> list[dict]:
        cutoff = datetime.now(timezone.utc).timestamp() - 60
        healthy = [n for n in self._nodes.values() if n.status == "active" and n.last_heartbeat.timestamp() > cutoff]
        return [{"id": n.id, "name": n.name, "region": n.region, "load": n.current_load, "capacity": n.capacity} for n in healthy]

    def balance_load(self) -> dict:
        healthy = [n for n in self._nodes.values() if n.status == "active"]
        if not healthy:
            return {"error": "No active nodes"}
        avg_load = sum(n.current_load for n in healthy) / len(healthy)
        return {"total_nodes": len(healthy), "avg_load": round(avg_load, 1), "status": "balanced" if avg_load < 80 else "needs_scaling"}

    def get_cluster_stats(self) -> dict:
        total = len(self._nodes)
        active = len([n for n in self._nodes.values() if n.status == "active"])
        return {"total_nodes": total, "active_nodes": active, "inactive_nodes": total - active}


cluster_manager = ClusterManager()
