"""Business OS — Department coordination, objectives, org memory, cross-functional workflows."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

DEPARTMENTS = {
    "engineering": {"headcount": 45, "budget": 2500000, "objectives": ["ship_v2.5", "reduce_incidents", "improve_coverage"]},
    "finance": {"headcount": 12, "budget": 800000, "objectives": ["budget_compliance", "cost_optimization", "revenue_forecast"]},
    "sales": {"headcount": 25, "budget": 1500000, "objectives": ["pipeline_growth", "quota_attainment", "deal_velocity"]},
    "hr": {"headcount": 8, "budget": 400000, "objectives": ["hiring_pipeline", "retention", "engagement"]},
    "marketing": {"headcount": 15, "budget": 1000000, "objectives": ["lead_gen", "brand_awareness", "content_output"]},
    "customer_success": {"headcount": 18, "budget": 900000, "objectives": ["nps_improvement", "renewal_rate", "expansion"]},
    "legal": {"headcount": 5, "budget": 300000, "objectives": ["compliance", "contract_review", "ip_protection"]},
    "operations": {"headcount": 10, "budget": 600000, "objectives": ["efficiency", "automation", "vendor_management"]},
}


class BusinessOperatingSystem:
    def __init__(self):
        self._objectives: list[dict] = []
        self._workflows: list[dict] = []
        self._memory: list[dict] = []

    def get_departments(self) -> list[dict]:
        return [{"name": k, "headcount": v["headcount"], "budget": v["budget"], "objectives": len(v["objectives"])} for k, v in DEPARTMENTS.items()]

    async def coordinate_workflow(self, workflow: dict) -> dict:
        depts = workflow.get("departments", [])
        self._workflows.append({"name": workflow.get("name", "unnamed"), "departments": depts, "status": "active", "created": datetime.now(timezone.utc).isoformat()})
        return {"workflow": workflow.get("name"), "departments": depts, "status": "orchestrated"}

    async def set_objective(self, department: str, objective: str, deadline: str) -> dict:
        self._objectives.append({"department": department, "objective": objective, "deadline": deadline, "status": "active"})
        return {"department": department, "objective": objective, "status": "set"}

    def get_org_memory(self, query: str) -> list[dict]:
        return [m for m in self._memory if query.lower() in m.get("content", "").lower()][-5:]

    async def get_business_health(self) -> dict:
        total_headcount = sum(d["headcount"] for d in DEPARTMENTS.values())
        total_budget = sum(d["budget"] for d in DEPARTMENTS.values())
        return {"departments": len(DEPARTMENTS), "total_headcount": total_headcount, "total_budget": total_budget, "active_objectives": len(self._objectives), "active_workflows": len(self._workflows)}
