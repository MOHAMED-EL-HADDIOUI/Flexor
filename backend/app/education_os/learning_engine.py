"""Universal Learning Engine — Personalized education, skill development, lifelong learning."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class LearningProfile:
    user_id: str
    skills: dict[str, float] = field(default_factory=dict)
    learning_style: str = "visual"
    goals: list[str] = field(default_factory=list)
    progress: float = 0.0


class UniversalLearningEngine:
    def __init__(self):
        self._profiles: dict[str, LearningProfile] = {}
        self._courses: list[dict] = []

    def get_or_create_profile(self, user_id: str) -> LearningProfile:
        if user_id not in self._profiles:
            self._profiles[user_id] = LearningProfile(user_id=user_id)
        return self._profiles[user_id]

    async def personalize_learning(self, user_id: str, context: dict) -> dict:
        profile = self.get_or_create_profile(user_id)
        weak_skills = [s for s, v in profile.skills.items() if v < 50]

        recommendations = []
        for skill in weak_skills[:3]:
            recommendations.append({
                "skill": skill,
                "current_level": profile.skills.get(skill, 0),
                "target_level": 70,
                "recommended_activities": ["practice", "review", "challenge"],
            })

        return {
            "user_id": user_id,
            "learning_style": profile.learning_style,
            "weak_skills": weak_skills,
            "recommendations": recommendations,
        }

    async def track_progress(self, user_id: str, skill: str, score: float):
        profile = self.get_or_create_profile(user_id)
        profile.skills[skill] = score
        total = sum(profile.skills.values())
        count = len(profile.skills)
        profile.progress = total / max(count, 1)

    async def get_learning_path(self, user_id: str) -> dict:
        profile = self.get_or_create_profile(user_id)
        weak_skills = sorted(profile.skills.items(), key=lambda x: x[1])[:5]

        return {
            "user_id": user_id,
            "current_progress": round(profile.progress, 1),
            "focus_areas": [{"skill": s, "level": round(l, 1)} for s, l in weak_skills],
            "estimated_completion": "3 months",
        }

    def get_profiles(self) -> list[dict]:
        return [{"user_id": p.user_id, "skills": len(p.skills), "progress": round(p.progress, 1)} for p in self._profiles.values()]
