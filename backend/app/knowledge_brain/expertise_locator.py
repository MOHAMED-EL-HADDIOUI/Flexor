"""Expertise Locator — Find experts and knowledge across the organization."""
from dataclasses import dataclass
from typing import Any


class ExpertiseLocator:
    def __init__(self):
        self._experts: dict[str, dict] = {}

    def register_expert(self, user_id: str, skills: list[str], proficiency: dict[str, float]):
        self._experts[user_id] = {"skills": skills, "proficiency": proficiency}

    async def find_experts(self, skill: str, min_proficiency: float = 0.5) -> list[dict]:
        experts = []
        for user_id, data in self._experts.items():
            if skill in data["skills"] and data["proficiency"].get(skill, 0) >= min_proficiency:
                experts.append({"user_id": user_id, "skill": skill, "proficiency": data["proficiency"].get(skill, 0)})
        return sorted(experts, key=lambda e: e["proficiency"], reverse=True)

    async def find_by_skills(self, skills: list[str]) -> list[dict]:
        experts = []
        for user_id, data in self._experts.items():
            matched = len(set(skills) & set(data["skills"]))
            if matched > 0:
                experts.append({"user_id": user_id, "matched_skills": matched, "total_skills": len(data["skills"])})
        return sorted(experts, key=lambda e: e["matched_skills"], reverse=True)

    def get_stats(self) -> dict:
        all_skills = set()
        for data in self._experts.values():
            all_skills.update(data["skills"])
        return {"total_experts": len(self._experts), "unique_skills": len(all_skills)}
