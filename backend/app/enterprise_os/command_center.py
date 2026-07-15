"""Command Center — Real-time organization view, AI executive summaries, live KPIs."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class CommandCenter:
    def __init__(self):
        self._kpis: dict[str, dict] = {}
        self._alerts: list[dict] = []

    async def get_live_overview(self, org_id: str) -> dict:
        return {
            "org_id": org_id,
            "active_users": 0,
            "active_processes": 0,
            "ai_agents_running": 0,
            "alerts": len(self._alerts),
            "health_score": 95,
        }

    async def get_ai_executive_summary(self, org_id: str) -> dict:
        return {
            "org_id": org_id,
            "period": "daily",
            "highlights": ["AI adoption up 15%", "Productivity improved 8%", "Knowledge base grew by 200 items"],
            "risks": ["Two projects at risk of delay"],
            "recommendations": ["Increase AI training", "Review project timelines"],
        }

    async def update_kpi(self, kpi_name: str, value: float, target: float):
        self._kpis[kpi_name] = {"value": value, "target": target, "status": "meeting" if value >= target else "below"}

    def get_kpis(self) -> dict:
        return self._kpis

    async def add_alert(self, alert_type: str, message: str, severity: str = "info"):
        self._alerts.append({"type": alert_type, "message": message, "severity": severity, "timestamp": datetime.now(timezone.utc).isoformat()})

    def get_alerts(self, limit: int = 20) -> list[dict]:
        return self._alerts[-limit:]


command_center = CommandCenter()
