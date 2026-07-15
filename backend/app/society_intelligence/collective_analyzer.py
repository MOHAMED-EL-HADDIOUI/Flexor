"""Collective Intelligence Analyzer — Analyze collaboration patterns, knowledge flow, innovation."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class CollaborationPattern:
    pattern_type: str
    participants: list[str]
    strength: float
    description: str


class CollectiveIntelligenceAnalyzer:
    def __init__(self):
        self._patterns: list[CollaborationPattern] = []
        self._knowledge_flow: list[dict] = []
        self._innovation_metrics: dict[str, float] = {}

    async def analyze_collaboration(self, interactions: list[dict]) -> dict:
        patterns = []
        collaboration_counts = {}
        for interaction in interactions:
            key = tuple(sorted([interaction.get("source", ""), interaction.get("target", "")]))
            collaboration_counts[key] = collaboration_counts.get(key, 0) + 1

        for (source, target), count in collaboration_counts.items():
            if count > 5:
                patterns.append(CollaborationPattern(
                    pattern_type="frequent_collaboration",
                    participants=[source, target],
                    strength=min(1.0, count / 20),
                    description=f"{source} and {target} collaborate frequently",
                ))

        self._patterns.extend(patterns)
        return {
            "total_interactions": len(interactions),
            "unique_collaborations": len(collaboration_counts),
            "patterns_detected": len(patterns),
        }

    async def analyze_knowledge_flow(self, knowledge_transfers: list[dict]) -> dict:
        flow_map = {}
        for transfer in knowledge_transfers:
            source = transfer.get("source", "")
            target = transfer.get("target", "")
            key = f"{source} -> {target}"
            flow_map[key] = flow_map.get(key, 0) + 1

        self._knowledge_flow = [{"flow": k, "count": v} for k, v in flow_map.items()]
        return {"total_transfers": len(knowledge_transfers), "unique_flows": len(flow_map)}

    async def measure_innovation(self, metrics: dict) -> dict:
        self._innovation_metrics.update(metrics)
        innovation_score = sum(metrics.values()) / max(len(metrics), 1)
        return {"innovation_score": round(innovation_score, 2), "metrics": metrics}

    def get_patterns(self) -> list[dict]:
        return [{"type": p.pattern_type, "participants": p.participants, "strength": round(p.strength, 2)} for p in self._patterns[-20:]]

    def get_knowledge_flow(self) -> list[dict]:
        return self._knowledge_flow[-20:]
