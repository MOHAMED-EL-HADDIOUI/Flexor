"""Workforce Manager — Manage human workers, AI agents, hybrid teams."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class WorkforceMember:
    id: str
    name: str
    member_type: str  # human, ai_agent, hybrid
    skills: list[str]
    productivity: float = 0.0
    status: str = "active"


class WorkforceManager:
    def __init__(self):
        self._members: dict[str, WorkforceMember] = {}
        self._teams: dict[str, list[str]] = {}
        self._counter = 0

    def add_member(self, name: str, member_type: str, skills: list[str]) -> WorkforceMember:
        self._counter += 1
        member = WorkforceMember(id=f"wm_{self._counter}", name=name, member_type=member_type, skills=skills)
        self._members[member.id] = member
        return member

    def create_team(self, team_name: str, member_ids: list[str]):
        self._teams[team_name] = member_ids

    def find_members(self, required_skills: list[str]) -> list[dict]:
        matches = []
        for member in self._members.values():
            if member.status != "active":
                continue
            matched = len(set(required_skills) & set(member.skills))
            if matched > 0:
                score = matched / len(required_skills)
                matches.append({"id": member.id, "name": member.name, "type": member.member_type, "score": round(score, 2)})
        return sorted(matches, key=lambda x: x["score"], reverse=True)

    async def measure_productivity(self, member_id: str, metrics: dict) -> dict:
        member = self._members.get(member_id)
        if not member:
            return {"error": "Member not found"}

        member.productivity = metrics.get("productivity_score", 0)
        return {"member_id": member_id, "productivity": member.productivity}

    def list_members(self, member_type: str | None = None) -> list[dict]:
        members = list(self._members.values())
        if member_type:
            members = [m for m in members if m.member_type == member_type]
        return [{"id": m.id, "name": m.name, "type": m.member_type, "skills": len(m.skills), "productivity": m.productivity} for m in members]

    def get_team(self, team_name: str) -> dict | None:
        member_ids = self._teams.get(team_name)
        if not member_ids:
            return None
        members = [self._members[mid] for mid in member_ids if mid in self._members]
        return {"team": team_name, "members": len(members), "types": list(set(m.member_type for m in members))}

    def get_stats(self) -> dict:
        types = {}
        for m in self._members.values():
            types[m.member_type] = types.get(m.member_type, 0) + 1
        return {"total_members": len(self._members), "by_type": types, "total_teams": len(self._teams)}
