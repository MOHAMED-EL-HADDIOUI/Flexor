"""Knowledge Discovery Agent — Find missing knowledge, generate research questions, discover connections."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Discovery:
    id: str
    discovery_type: str
    description: str
    confidence: float
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class KnowledgeDiscoveryAgent:
    def __init__(self):
        self._discoveries: list[Discovery] = []
        self._research_questions: list[dict] = []
        self._counter = 0

    async def find_missing_knowledge(self, knowledge_graph: dict) -> list[dict]:
        gaps = []
        nodes = knowledge_graph.get("nodes", [])
        edges = knowledge_graph.get("edges", [])

        for node in nodes:
            connected = len([e for e in edges if e.get("source") == node.get("id") or e.get("target") == node.get("id")])
            if connected < 2:
                gaps.append({"node_id": node.get("id"), "node_name": node.get("name"), "issue": "Low connectivity", "connections": connected})

        return gaps

    async def generate_research_questions(self, context: dict) -> list[dict]:
        questions = []
        if context.get("knowledge_gaps", 0) > 5:
            questions.append({"question": "What are the most impactful knowledge gaps to address?", "priority": "high"})
        if context.get("emerging_trends", 0) > 3:
            questions.append({"question": "How do emerging trends relate to existing knowledge?", "priority": "medium"})
        self._research_questions.extend(questions)
        return questions

    async def discover_connections(self, knowledge_items: list[dict]) -> list[dict]:
        connections = []
        for i, item1 in enumerate(knowledge_items):
            for item2 in knowledge_items[i+1:]:
                shared_terms = set(item1.get("terms", [])) & set(item2.get("terms", []))
                if len(shared_terms) >= 2:
                    connections.append({
                        "item1": item1.get("id"),
                        "item2": item2.get("id"),
                        "shared_terms": list(shared_terms),
                        "strength": len(shared_terms) / 10,
                    })
        return connections

    async def record_discovery(self, discovery_type: str, description: str, confidence: float) -> dict:
        self._counter += 1
        discovery = Discovery(
            id=f"disc_{self._counter}",
            discovery_type=discovery_type,
            description=description,
            confidence=confidence,
        )
        self._discoveries.append(discovery)
        return {"discovery_id": discovery.id, "type": discovery_type}

    def get_discoveries(self) -> list[dict]:
        return [{"id": d.id, "type": d.discovery_type, "description": d.description, "confidence": d.confidence} for d in self._discoveries[-20:]]

    def get_research_questions(self) -> list[dict]:
        return self._research_questions[-20:]
