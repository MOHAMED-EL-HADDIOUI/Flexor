"""Vertical Agent Registry — Industry-specific AI agents."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


VERTICAL_AGENTS = {
    "medical_assistant": {"name": "Medical Assistant", "industry": "healthcare", "capabilities": ["patient_analysis", "clinical_support", "documentation"], "compliance": ["HIPAA"]},
    "financial_analyst": {"name": "Financial Analyst", "industry": "finance", "capabilities": ["risk_analysis", "portfolio_optimization", "reporting"], "compliance": ["SOX", "PCI-DSS"]},
    "compliance_officer": {"name": "Compliance Officer", "industry": "general", "capabilities": ["policy_enforcement", "audit_support", "regulatory_tracking"], "compliance": ["all"]},
    "manufacturing_planner": {"name": "Manufacturing Planner", "industry": "manufacturing", "capabilities": ["production_planning", "quality_control", "maintenance"], "compliance": ["ISO_9001"]},
    "supply_chain_optimizer": {"name": "Supply Chain Optimizer", "industry": "logistics", "capabilities": ["route_optimization", "inventory_management", "demand_forecasting"], "compliance": []},
    "legal_assistant": {"name": "Legal Assistant", "industry": "legal", "capabilities": ["document_review", "case_analysis", "compliance_check"], "compliance": ["SOX", "GDPR"]},
    "sales_advisor": {"name": "Sales Advisor", "industry": "retail", "capabilities": ["lead_scoring", "pipeline_management", "forecasting"], "compliance": []},
    "hr_advisor": {"name": "HR Advisor", "industry": "general", "capabilities": ["recruitment", "performance_review", "compliance"], "compliance": ["FERPA"]},
    "education_coach": {"name": "Education Coach", "industry": "education", "capabilities": ["curriculum_design", "student_assessment", "learning_paths"], "compliance": ["FERPA"]},
    "operations_manager": {"name": "Operations Manager", "industry": "general", "capabilities": ["process_optimization", "resource_allocation", "monitoring"], "compliance": []},
}


class VerticalAgentRegistry:
    def __init__(self):
        self._agents: dict[str, dict] = {}
        self._deployed: list[str] = []

    def list_agents(self, industry: str | None = None) -> list[dict]:
        agents = list(VERTICAL_AGENTS.items())
        if industry:
            agents = [(k, v) for k, v in agents if v["industry"] == industry or v["industry"] == "general"]
        return [{"id": k, "name": v["name"], "industry": v["industry"], "capabilities": v["capabilities"]} for k, v in agents]

    def deploy_agent(self, agent_id: str) -> dict:
        agent = VERTICAL_AGENTS.get(agent_id)
        if not agent:
            return {"error": "Agent not found"}
        self._deployed.append(agent_id)
        return {"agent_id": agent_id, "name": agent["name"], "status": "deployed"}

    def get_agent(self, agent_id: str) -> dict | None:
        return VERTICAL_AGENTS.get(agent_id)

    def get_deployed(self) -> list[dict]:
        return [{"id": a, "name": VERTICAL_AGENTS.get(a, {}).get("name", "unknown")} for a in self._deployed]

    def get_industry_agents(self, industry: str) -> list[dict]:
        return [{"id": k, "name": v["name"], "capabilities": v["capabilities"]} for k, v in VERTICAL_AGENTS.items() if v["industry"] == industry]
