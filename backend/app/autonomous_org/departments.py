"""Virtual Department Manager — Create and manage AI departments."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AIDepartment:
    id: str
    name: str
    department_type: str
    agents: list[str] = field(default_factory=list)
    metrics: dict[str, float] = field(default_factory=dict)
    status: str = "active"


DEPARTMENT_TEMPLATES = {
    "research": {"description": "AI Research & Development", "capabilities": ["hypothesis_generation", "experiment_design", "data_analysis"]},
    "engineering": {"description": "AI Engineering & Development", "capabilities": ["code_generation", "testing", "deployment"]},
    "marketing": {"description": "AI Marketing & Growth", "capabilities": ["content_creation", "analytics", "campaign_optimization"]},
    "finance": {"description": "AI Financial Analysis", "capabilities": ["budget_analysis", "risk_assessment", "forecasting"]},
    "operations": {"description": "AI Operations Management", "capabilities": ["workflow_automation", "resource_optimization", "monitoring"]},
    "strategy": {"description": "AI Strategic Planning", "capabilities": ["market_analysis", "competitive_intelligence", "scenario_planning"]},
}


class VirtualDepartmentManager:
    def __init__(self):
        self._departments: dict[str, AIDepartment] = {}
        self._counter = 0

    def create_department(self, name: str, department_type: str) -> AIDepartment:
        self._counter += 1
        template = DEPARTMENT_TEMPLATES.get(department_type, {})
        department = AIDepartment(
            id=f"dept_{self._counter}",
            name=name,
            department_type=department_type,
        )
        self._departments[department.id] = department
        return department

    def assign_agent(self, department_id: str, agent_id: str):
        dept = self._departments.get(department_id)
        if dept and agent_id not in dept.agents:
            dept.agents.append(agent_id)

    def get_department(self, department_id: str) -> dict | None:
        dept = self._departments.get(department_id)
        if not dept:
            return None
        return {"id": dept.id, "name": dept.name, "type": dept.department_type, "agents": len(dept.agents), "status": dept.status}

    def list_departments(self) -> list[dict]:
        return [{"id": d.id, "name": d.name, "type": d.department_type, "agents": len(d.agents)} for d in self._departments.values()]

    def get_department_templates(self) -> dict:
        return {k: v["description"] for k, v in DEPARTMENT_TEMPLATES.items()}
