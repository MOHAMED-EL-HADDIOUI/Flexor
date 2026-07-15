"""Executive Dashboard — Company overview, department dashboards, KPI scorecards."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class ExecutiveDashboard:
    def __init__(self):
        self._metrics: dict[str, dict] = {}

    async def get_company_overview(self, org_id: str) -> dict:
        return {
            "org_id": org_id,
            "total_users": self._metrics.get(org_id, {}).get("users", 0),
            "active_users": self._metrics.get(org_id, {}).get("active_users", 0),
            "challenges_completed": self._metrics.get(org_id, {}).get("challenges", 0),
            "ai_usage_hours": self._metrics.get(org_id, {}).get("ai_hours", 0),
            "knowledge_items": self._metrics.get(org_id, {}).get("knowledge", 0),
            "productivity_score": self._metrics.get(org_id, {}).get("productivity", 75),
        }

    async def get_department_dashboard(self, org_id: str, department: str) -> dict:
        return {
            "org_id": org_id,
            "department": department,
            "team_size": 10,
            "avg_productivity": 78,
            "active_projects": 3,
            "knowledge_contributions": 15,
            "ai_adoption_rate": 0.65,
        }

    async def get_kpi_scorecards(self, org_id: str) -> dict:
        return {
            "kpi_cards": [
                {"name": "Productivity", "value": 78, "target": 85, "trend": "improving"},
                {"name": "AI Adoption", "value": 65, "target": 80, "trend": "improving"},
                {"name": "Knowledge Growth", "value": 12, "target": 15, "trend": "stable"},
                {"name": "Delivery Rate", "value": 92, "target": 95, "trend": "improving"},
            ]
        }

    async def get_executive_summary(self, org_id: str) -> dict:
        return {
            "org_id": org_id,
            "period": "monthly",
            "highlights": ["AI adoption up 15%", "Productivity improved 8%", "Knowledge base grew by 200 items"],
            "risks": ["Two projects at risk of delay", "AI costs trending up"],
            "recommendations": ["Increase AI training", "Review project timelines"],
        }

    async def update_metrics(self, org_id: str, metrics: dict):
        if org_id not in self._metrics:
            self._metrics[org_id] = {}
        self._metrics[org_id].update(metrics)
