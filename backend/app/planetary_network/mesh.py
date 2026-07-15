"""Global Intelligence Mesh — Connect cognitive nodes, discover intelligence, route problems."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CognitiveNode:
    id: str
    node_type: str  # user, organization, agent, knowledge_source
    capabilities: list[str]
    trust_score: float = 0.5
    latency_ms: float = 100.0
    status: str = "active"
    region: str = "default"
    last_seen: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class GlobalIntelligenceMesh:
    def __init__(self):
        self._nodes: dict[str, CognitiveNode] = {}
        self._connections: list[dict] = []
        self._routes: list[dict] = []

    def register_node(self, node_id: str, node_type: str, capabilities: list[str], region: str = "default") -> CognitiveNode:
        node = CognitiveNode(id=node_id, node_type=node_type, capabilities=capabilities, region=region)
        self._nodes[node_id] = node
        return node

    def discover_intelligence(self, required_capabilities: list[str], region: str | None = None) -> list[dict]:
        matches = []
        for node in self._nodes.values():
            if node.status != "active":
                continue
            if region and node.region != region:
                continue
            matched = len(set(required_capabilities) & set(node.capabilities))
            if matched > 0:
                score = matched / len(required_capabilities) * node.trust_score * (1 / max(node.latency_ms / 100, 0.1))
                matches.append({
                    "node_id": node.id,
                    "type": node.node_type,
                    "score": round(score, 3),
                    "capabilities": node.capabilities,
                    "region": node.region,
                })
        return sorted(matches, key=lambda x: x["score"], reverse=True)

    async def route_problem(self, problem: dict, constraints: dict | None = None) -> dict:
        required = problem.get("required_capabilities", [])
        region = constraints.get("region") if constraints else None
        candidates = self.discover_intelligence(required, region)

        if not candidates:
            return {"error": "No suitable nodes found"}

        selected = candidates[:3]
        self._routes.append({
            "problem": problem.get("description", ""),
            "selected_nodes": [c["node_id"] for c in selected],
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {
            "selected_nodes": selected,
            "strategy": "parallel" if len(selected) > 1 else "single",
            "estimated_latency": max(c.get("latency_ms", 100) for c in selected) if selected else 0,
        }

    async def coordinate_agents(self, task: dict, agents: list[str]) -> dict:
        assignments = []
        for agent_id in agents:
            node = self._nodes.get(agent_id)
            if node:
                assignments.append({
                    "agent_id": agent_id,
                    "role": "primary" if not assignments else "support",
                    "capabilities": node.capabilities[:3],
                })

        return {"task": task.get("description", ""), "assignments": assignments}

    def get_node(self, node_id: str) -> dict | None:
        node = self._nodes.get(node_id)
        if not node:
            return None
        return {"id": node.id, "type": node.node_type, "capabilities": node.capabilities, "trust": node.trust_score, "region": node.region}

    def get_mesh_stats(self) -> dict:
        regions = {}
        for node in self._nodes.values():
            regions[node.region] = regions.get(node.region, 0) + 1
        return {
            "total_nodes": len(self._nodes),
            "active_nodes": len([n for n in self._nodes.values() if n.status == "active"]),
            "total_routes": len(self._routes),
            "regions": regions,
        }
