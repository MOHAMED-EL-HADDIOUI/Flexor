"""Daily Dashboard — Today summary, AI recommendations, goals, progress, cognitive score."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class DailyDashboard:
    def __init__(self):
        self._daily_data: dict[str, dict] = {}

    async def get_daily_summary(self, user_id: str, context: dict) -> dict:
        summary = {
            "date": datetime.now(timezone.utc).date().isoformat(),
            "cognitive_score": context.get("cognitive_score", 50),
            "streak_days": context.get("streak_days", 0),
            "challenges_today": context.get("challenges_today", 0),
            "focus_minutes": context.get("focus_minutes", 0),
            "recommendations": await self._generate_recommendations(user_context),
            "goals": context.get("goals", []),
            "learning_streak": context.get("learning_streak", 0),
            "ai_insights": self._generate_insights(context),
        }
        self._daily_data[user_id] = summary
        return summary

    async def _generate_recommendations(self, context: dict) -> list[dict]:
        recs = []
        if context.get("challenges_today", 0) == 0:
            recs.append({"type": "challenge", "message": "Start your first challenge today", "priority": "high"})
        if context.get("focus_minutes", 0) < 30:
            recs.append({"type": "focus", "message": "Try a 25-minute focus session", "priority": "medium"})
        if context.get("weak_skills"):
            recs.append({"type": "learning", "message": f"Practice {context['weak_skills'][0]}", "priority": "high"})
        return recs

    def _generate_insights(self, context: dict) -> list[str]:
        insights = []
        if context.get("streak_days", 0) > 7:
            insights.append(f"Amazing {context['streak_days']}-day streak!")
        if context.get("challenges_today", 0) > 3:
            insights.append("Great productivity today!")
        return insights

    def get_dashboard(self, user_id: str) -> dict:
        return self._daily_data.get(user_id, {"date": datetime.now(timezone.utc).date().isoformat(), "status": "no_data"})
