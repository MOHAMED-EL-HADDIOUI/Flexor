"""Product Analyst Agent — Analyze user behavior, feature usage, conversion, retention."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class UserBehavior:
    user_id: str
    features_used: list[str]
    session_duration: float
    challenges_completed: int
    score_trend: float
    engagement_score: float


class ProductAnalystAgent:
    def __init__(self):
        self._behaviors: dict[str, UserBehavior] = {}
        self._insights: list[dict] = []

    async def analyze_user(self, user_id: str, data: dict) -> dict:
        behavior = UserBehavior(
            user_id=user_id,
            features_used=data.get("features_used", []),
            session_duration=data.get("session_duration", 0),
            challenges_completed=data.get("challenges_completed", 0),
            score_trend=data.get("score_trend", 0),
            engagement_score=data.get("engagement_score", 50),
        )
        self._behaviors[user_id] = behavior

        insights = []
        if behavior.engagement_score < 30:
            insights.append({"type": "low_engagement", "user_id": user_id, "severity": "high"})
        if behavior.score_trend < -5:
            insights.append({"type": "declining_performance", "user_id": user_id, "severity": "medium"})
        if behavior.session_duration > 3600:
            insights.append({"type": "extended_session", "user_id": user_id, "severity": "low"})

        self._insights.extend(insights)
        return {"user_id": user_id, "insights": insights}

    async def analyze_conversion(self, users: list[dict]) -> dict:
        total = len(users)
        converted = len([u for u in users if u.get("converted", False)])
        conversion_rate = (converted / max(total, 1)) * 100

        return {
            "total_users": total,
            "converted": converted,
            "conversion_rate": round(conversion_rate, 1),
            "factors": self._identify_conversion_factors(users),
        }

    async def analyze_retention(self, users: list[dict], period_days: int = 30) -> dict:
        active = len([u for u in users if u.get("last_active_days", 999) <= period_days])
        retention_rate = (active / max(len(users), 1)) * 100

        return {
            "total_users": len(users),
            "active_users": active,
            "retention_rate": round(retention_rate, 1),
            "period_days": period_days,
        }

    def _identify_conversion_factors(self, users: list[dict]) -> list[str]:
        factors = []
        high_engagement = [u for u in users if u.get("engagement_score", 0) > 70]
        if len(high_engagement) > len(users) * 0.3:
            factors.append("High engagement correlates with conversion")
        return factors

    def get_insights(self) -> list[dict]:
        return self._insights[-20:]

    def get_metrics(self) -> dict:
        return {"total_users_analyzed": len(self._behaviors), "total_insights": len(self._insights)}
