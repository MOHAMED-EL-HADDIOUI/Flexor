"""ForecastEngine — Project completion, workload, hiring, delivery, budget forecasts."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class ForecastEngine:
    def __init__(self):
        self._forecasts: list[dict] = []

    async def forecast_project_completion(self, project_id: str, current_progress: float, velocity: float) -> dict:
        remaining = 100 - current_progress
        days_to_complete = remaining / max(velocity, 0.1)
        completion_date = datetime.now(timezone.utc) + timedelta(days=days_to_complete)

        return {
            "project_id": project_id,
            "current_progress": round(current_progress, 1),
            "velocity": round(velocity, 1),
            "estimated_days": round(days_to_complete, 1),
            "estimated_completion": completion_date.date().isoformat(),
            "confidence": round(min(0.9, 0.5 + len(str(project_id)) * 0.05), 2),
        }

    async def forecast_workload(self, org_id: str, historical_data: list[dict]) -> dict:
        if not historical_data:
            return {"org_id": org_id, "forecast": "insufficient_data"}

        avg_tasks = sum(d.get("tasks", 0) for d in historical_data) / len(historical_data)
        trend = (historical_data[-1].get("tasks", 0) - historical_data[0].get("tasks", 0)) / max(len(historical_data), 1)

        return {
            "org_id": org_id,
            "current_avg": round(avg_tasks, 1),
            "trend": round(trend, 2),
            "forecast_next_week": round(avg_tasks + trend * 7, 1),
            "recommendation": "Increase capacity" if trend > 2 else "Monitor workload",
        }

    async def forecast_budget(self, org_id: str, current_spend: float, budget: float, daily_rate: float) -> dict:
        remaining = budget - current_spend
        days_remaining = remaining / max(daily_rate, 0.01)
        burn_date = datetime.now(timezone.utc) + timedelta(days=days_remaining)

        return {
            "org_id": org_id,
            "budget": budget,
            "spent": round(current_spend, 2),
            "remaining": round(remaining, 2),
            "daily_rate": round(daily_rate, 2),
            "estimated_burn_date": burn_date.date().isoformat(),
            "on_track": days_remaining > 30,
        }

    async def forecast_delivery_risk(self, project_id: str, milestones: list[dict]) -> dict:
        overdue = [m for m in milestones if m.get("due_date") and m["due_date"] < datetime.now(timezone.utc).date().isoformat()]
        at_risk = [m for m in milestones if m.get("status") == "at_risk"]

        risk_score = (len(overdue) * 0.4 + len(at_risk) * 0.3) / max(len(milestones), 1)

        return {
            "project_id": project_id,
            "total_milestones": len(milestones),
            "overdue": len(overdue),
            "at_risk": len(at_risk),
            "risk_score": round(min(1.0, risk_score), 2),
            "risk_level": "high" if risk_score > 0.5 else "medium" if risk_score > 0.2 else "low",
        }

    async def forecast_capacity(self, org_id: str, team_size: int, avg_utilization: float) -> dict:
        available_capacity = team_size * 8 * 5  # hours per week
        used_capacity = available_capacity * avg_utilization
        free_capacity = available_capacity - used_capacity

        return {
            "org_id": org_id,
            "team_size": team_size,
            "available_hours_weekly": available_capacity,
            "used_hours_weekly": round(used_capacity, 1),
            "free_hours_weekly": round(free_capacity, 1),
            "utilization": round(avg_utilization * 100, 1),
            "recommendation": "Hire" if free_capacity < 20 else "Optimize" if free_capacity > 100 else "Balanced",
        }


from datetime import timedelta
