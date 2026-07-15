"""Insight Engine — Generate actionable insights from analytics data."""
from dataclasses import dataclass
from typing import Any


class InsightEngine:
    def generate_insights(self, metrics: dict) -> list[dict]:
        insights = []

        if metrics.get("focus_minutes", 0) < 30:
            insights.append({"type": "focus", "insight": "Low focus time today", "action": "Try a 25-minute Pomodoro session", "priority": "high"})

        if metrics.get("challenges_completed", 0) == 0:
            insights.append({"type": "learning", "insight": "No challenges completed today", "action": "Complete at least one challenge", "priority": "high"})

        if metrics.get("streak_days", 0) > 7:
            insights.append({"type": "streak", "insight": f"Great {metrics['streak_days']}-day streak!", "action": "Keep it going!", "priority": "low"})

        if metrics.get("notes_created", 0) == 0:
            insights.append({"type": "knowledge", "insight": "No new notes today", "action": "Capture one insight from your work", "priority": "medium"})

        return insights

    def generate_weekly_summary(self, weekly_metrics: dict) -> dict:
        return {
            "total_focus_hours": round(weekly_metrics.get("focus_minutes", 0) / 60, 1),
            "challenges_completed": weekly_metrics.get("challenges_completed", 0),
            "avg_score": weekly_metrics.get("avg_score", 0),
            "notes_created": weekly_metrics.get("notes_created", 0),
            "collaboration_events": weekly_metrics.get("collaboration_events", 0),
            "top_achievement": weekly_metrics.get("top_achievement", "Consistent practice"),
            "area_for_improvement": weekly_metrics.get("area_for_improvement", "Focus time"),
        }

    def generate_monthly_report(self, monthly_metrics: dict) -> dict:
        return {
            "total_focus_hours": round(monthly_metrics.get("focus_minutes", 0) / 60, 1),
            "challenges_completed": monthly_metrics.get("challenges_completed", 0),
            "avg_score_trend": monthly_metrics.get("avg_score_trend", "stable"),
            "knowledge_growth": monthly_metrics.get("knowledge_growth", 0),
            "collaboration_score": monthly_metrics.get("collaboration_score", 0),
            "highlights": monthly_metrics.get("highlights", []),
            "recommendations": monthly_metrics.get("recommendations", []),
        }


insight_engine = InsightEngine()
