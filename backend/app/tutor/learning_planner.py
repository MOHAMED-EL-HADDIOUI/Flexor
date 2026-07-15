"""Learning Planner — Generate daily plans, weekly roadmaps, long-term objectives."""
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Any


@dataclass
class LearningPlan:
    user_id: str
    plan_type: str  # daily, weekly, long_term
    goals: list[dict]
    activities: list[dict]
    milestones: list[dict]
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class LearningPlanner:
    def __init__(self):
        self._plans: dict[str, list[LearningPlan]] = {}

    async def generate_daily_plan(self, user_id: str, context: dict) -> dict:
        weak_skills = context.get("weak_skills", [])
        current_level = context.get("overall_score", 50)

        activities = []
        for skill in weak_skills[:3]:
            activities.append({
                "type": "practice",
                "skill": skill,
                "duration_minutes": 15,
                "difficulty": "medium" if current_level > 50 else "easy",
            })

        activities.append({"type": "challenge", "duration_minutes": 20, "difficulty": "medium"})
        activities.append({"type": "review", "duration_minutes": 10})

        plan = LearningPlan(
            user_id=user_id,
            plan_type="daily",
            goals=[{"description": f"Improve {s}", "target": 70} for s in weak_skills[:2]],
            activities=activities,
            milestones=[],
        )

        if user_id not in self._plans:
            self._plans[user_id] = []
        self._plans[user_id].append(plan)

        return {
            "date": datetime.now(timezone.utc).date().isoformat(),
            "activities": activities,
            "estimated_duration": sum(a.get("duration_minutes", 0) for a in activities),
            "focus_areas": weak_skills[:3],
        }

    async def generate_weekly_roadmap(self, user_id: str, context: dict) -> dict:
        weak_skills = context.get("weak_skills", [])
        goals = []
        for skill in weak_skills[:3]:
            goals.append({
                "skill": skill,
                "current_level": context.get("skill_levels", {}).get(skill, 50),
                "target_level": min(100, context.get("skill_levels", {}).get(skill, 50) + 15),
                "activities_needed": 5,
            })

        return {
            "week_start": datetime.now(timezone.utc).date().isoformat(),
            "goals": goals,
            "daily_plan_recommended": True,
            "milestones": [{"day": i, "activity": "practice"} for i in range(1, 8)],
        }

    async def generate_long_term_objectives(self, user_id: str, context: dict) -> dict:
        overall = context.get("overall_score", 50)
        return {
            "user_id": user_id,
            "current_level": overall,
            "objectives": [
                {"description": "Reach 70+ overall score", "target": 70, "timeline": "3 months"},
                {"description": "Master all cognitive dimensions", "target": 80, "timeline": "6 months"},
                {"description": "Achieve independent problem solving", "target": 90, "timeline": "12 months"},
            ],
            "milestones": [
                {"month": 1, "target": 55, "focus": "Foundations"},
                {"month": 3, "target": 70, "focus": "Intermediate skills"},
                {"month": 6, "target": 80, "focus": "Advanced techniques"},
                {"month": 12, "target": 90, "focus": "Mastery"},
            ],
        }

    def get_plans(self, user_id: str) -> list[dict]:
        plans = self._plans.get(user_id, [])
        return [{"type": p.plan_type, "goals": len(p.goals), "activities": len(p.activities), "created_at": p.created_at.isoformat()} for p in plans[-10:]]
