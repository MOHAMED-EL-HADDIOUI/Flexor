"""Skill Graph — Cognitive knowledge representation."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class SkillNode:
    id: str
    name: str
    category: str
    level: float = 0.0
    prerequisites: list[str] = field(default_factory=list)
    dependents: list[str] = field(default_factory=list)
    properties: dict[str, Any] = field(default_factory=dict)


@dataclass
class SkillEdge:
    source: str
    target: str
    relationship: str  # prerequisite, related, improves, depends_on
    weight: float = 1.0


class SkillGraph:
    def __init__(self):
        self._nodes: dict[str, SkillNode] = {}
        self._edges: list[SkillEdge] = []

    def add_skill(self, skill: SkillNode):
        self._nodes[skill.id] = skill

    def add_relationship(self, edge: SkillEdge):
        self._edges.append(edge)
        if edge.source in self._nodes:
            self._nodes[edge.source].dependents.append(edge.target)
        if edge.target in self._nodes:
            self._nodes[edge.target].prerequisites.append(edge.source)

    def get_prerequisites(self, skill_id: str) -> list[SkillNode]:
        node = self._nodes.get(skill_id)
        if not node:
            return []
        return [self._nodes[pid] for pid in node.prerequisites if pid in self._nodes]

    def get_dependents(self, skill_id: str) -> list[SkillNode]:
        node = self._nodes.get(skill_id)
        if not node:
            return []
        return [self._nodes[did] for did in node.dependents if did in self._nodes]

    def find_learning_path(self, start: str, end: str) -> list[SkillNode]:
        if start not in self._nodes or end not in self._nodes:
            return []
        visited = set()
        queue = [(start, [start])]
        while queue:
            current, path = queue.pop(0)
            if current == end:
                return [self._nodes[n] for n in path]
            visited.add(current)
            for edge in self._edges:
                if edge.source == current and edge.target not in visited:
                    queue.append((edge.target, path + [edge.target]))
        return []

    def identify_gaps(self, user_skills: dict[str, float]) -> list[dict]:
        gaps = []
        for skill_id, node in self._nodes.items():
            user_level = user_skills.get(skill_id, 0)
            if user_level < 40:
                prereqs_met = all(user_skills.get(pid, 0) >= 50 for pid in node.prerequisites)
                gaps.append({"skill": skill_id, "name": node.name, "level": user_level, "prereqs_met": prereqs_met})
        return sorted(gaps, key=lambda g: g["level"])

    def get_stats(self) -> dict:
        return {
            "total_skills": len(self._nodes),
            "total_relationships": len(self._edges),
            "categories": list(set(n.category for n in self._nodes.values())),
        }
