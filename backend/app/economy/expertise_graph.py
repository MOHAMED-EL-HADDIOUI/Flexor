"""Expertise Graph — Track skills, experts, communities."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Expert:
    user_id: str
    skills: dict[str, float]
    reputation: float = 0.0
    contributions: int = 0


class ExpertiseGraph:
    def __init__(self):
        self._experts: dict[str, Expert] = {}
        self._communities: dict[str, list[str]] = {}

    def register_expert(self, user_id: str, skills: dict[str, float]) -> Expert:
        expert = Expert(user_id=user_id, skills=skills)
        self._experts[user_id] = expert
        return expert

    def find_experts(self, skill: str, min_proficiency: float = 0.5) -> list[dict]:
        experts = []
        for expert in self._experts.values():
            if skill in expert.skills and expert.skills[skill] >= min_proficiency:
                experts.append({"user_id": expert.user_id, "proficiency": expert.skills[skill], "reputation": expert.reputation})
        return sorted(experts, key=lambda e: e["proficiency"], reverse=True)

    def add_to_community(self, community: str, user_id: str):
        if community not in self._communities:
            self._communities[community] = []
        if user_id not in self._communities[community]:
            self._communities[community].append(user_id)

    def get_community_members(self, community: str) -> list[str]:
        return self._communities.get(community, [])

    def get_stats(self) -> dict:
        return {"total_experts": len(self._experts), "total_communities": len(self._communities)}
