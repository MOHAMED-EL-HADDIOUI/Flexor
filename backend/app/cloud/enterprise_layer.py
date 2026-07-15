"""Organization Intelligence Layer — Company cognitive map, skill intelligence, workforce analytics."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class OrganizationIntelligence:
    org_id: str
    cognitive_map: dict[str, Any] = field(default_factory=dict)
    skill_distribution: dict[str, float] = field(default_factory=dict)
    workforce_analytics: dict[str, Any] = field(default_factory=dict)
    last_updated: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class OrganizationIntelligenceLayer:
    def __init__(self):
        self._orgs: dict[str, OrganizationIntelligence] = {}

    async def build_cognitive_map(self, org_id: str, user_data: list[dict]) -> dict:
        skill_counts = {}
        for user in user_data:
            for skill, score in user.get("skills", {}).items():
                if skill not in skill_counts:
                    skill_counts[skill] = []
                skill_counts[skill].append(score)

        skill_distribution = {skill: round(sum(scores) / len(scores), 1) for skill, scores in skill_counts.items()}

        if org_id not in self._orgs:
            self._orgs[org_id] = OrganizationIntelligence(org_id=org_id)

        self._orgs[org_id].cognitive_map = skill_distribution
        self._orgs[org_id].skill_distribution = skill_distribution
        self._orgs[org_id].last_updated = datetime.now(timezone.utc)

        return {
            "org_id": org_id,
            "skill_distribution": skill_distribution,
            "total_users": len(user_data),
            "strongest_skill": max(skill_distribution.items(), key=lambda x: x[1])[0] if skill_distribution else "none",
            "weakest_skill": min(skill_distribution.items(), key=lambda x: x[1])[0] if skill_distribution else "none",
        }

    async def get_workforce_analytics(self, org_id: str) -> dict:
        org = self._orgs.get(org_id)
        if not org:
            return {"error": "Organization not found"}

        return {
            "org_id": org_id,
            "avg_skill_score": round(sum(org.skill_distribution.values()) / max(len(org.skill_distribution), 1), 1),
            "skill_coverage": len(org.skill_distribution),
            "last_updated": org.last_updated.isoformat(),
        }

    async def identify_skill_gaps(self, org_id: str, target_skills: list[str]) -> list[dict]:
        org = self._orgs.get(org_id)
        if not org:
            return []

        gaps = []
        for skill in target_skills:
            avg_score = org.skill_distribution.get(skill, 0)
            if avg_score < 50:
                gaps.append({"skill": skill, "current_score": avg_score, "gap": 50 - avg_score})

        return sorted(gaps, key=lambda g: g["gap"], reverse=True)

    def list_organizations(self) -> list[dict]:
        return [{"org_id": o.org_id, "skills": len(o.skill_distribution), "last_updated": o.last_updated.isoformat()} for o in self._orgs.values()]
