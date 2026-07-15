"""Team Intelligence Engine — Analyze team knowledge, collaboration patterns, productivity."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class TeamProfile:
    team_id: str
    members: list[dict]
    collective_skills: dict[str, float]
    collaboration_score: float = 0.0


class TeamIntelligenceEngine:
    def __init__(self):
        self._teams: dict[str, TeamProfile] = {}

    async def analyze_team(self, team_id: str, members: list[dict]) -> dict:
        collective_skills = {}
        for member in members:
            for skill, score in member.get("skills", {}).items():
                if skill not in collective_skills:
                    collective_skills[skill] = []
                collective_skills[skill].append(score)

        avg_skills = {skill: round(sum(scores) / len(scores), 1) for skill, scores in collective_skills.items()}

        self._teams[team_id] = TeamProfile(
            team_id=team_id,
            members=members,
            collective_skills=avg_skills,
        )

        return {
            "team_id": team_id,
            "member_count": len(members),
            "collective_skills": avg_skills,
            "strongest_skill": max(avg_skills.items(), key=lambda x: x[1])[0] if avg_skills else "none",
            "weakest_skill": min(avg_skills.items(), key=lambda x: x[1])[0] if avg_skills else "none",
        }

    async def identify_collaboration_patterns(self, team_id: str) -> dict:
        team = self._teams.get(team_id)
        if not team:
            return {"error": "Team not found"}

        return {
            "team_id": team_id,
            "member_count": len(team.members),
            "skill_diversity": len(team.collective_skills),
            "recommendation": "Good diversity" if len(team.collective_skills) > 5 else "Consider adding diverse skills",
        }

    async def measure_productivity(self, team_id: str, metrics: dict) -> dict:
        return {
            "team_id": team_id,
            "tasks_completed": metrics.get("tasks_completed", 0),
            "avg_score": metrics.get("avg_score", 0),
            "collaboration_efficiency": round(metrics.get("tasks_completed", 0) / max(metrics.get("total_hours", 1), 1), 2),
        }

    def list_teams(self) -> list[dict]:
        return [{"team_id": t.team_id, "members": len(t.members), "skills": len(t.collective_skills)} for t in self._teams.values()]
