"""Industry Marketplace — Starter kits, certified templates, specialized agents, vertical workflows."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


INDUSTRY_SOLUTIONS = {
    "healthcare": {"starter_kit": "Healthcare AI Starter", "templates": ["patient_onboarding", "clinical_workflow", "billing_coding"], "agents": ["medical_assistant", "compliance_officer"], "workflows": ["patient_intake", "diagnosis_support", "treatment_planning"]},
    "finance": {"starter_kit": "Finance AI Starter", "templates": ["transaction_processing", "risk_assessment", "compliance_reporting"], "agents": ["financial_analyst", "compliance_officer"], "workflows": ["loan_processing", "fraud_detection", "regulatory_compliance"]},
    "manufacturing": {"starter_kit": "Manufacturing AI Starter", "templates": ["production_planning", "quality_inspection", "maintenance_scheduling"], "agents": ["manufacturing_planner", "supply_chain_optimizer"], "workflows": ["production_monitoring", "quality_control", "predictive_maintenance"]},
    "retail": {"starter_kit": "Retail AI Starter", "templates": ["inventory_management", "customer_segmentation", "promotion_optimization"], "agents": ["sales_advisor", "customer_analyst"], "workflows": ["demand_forecasting", "customer_journey", "loyalty_program"]},
    "education": {"starter_kit": "Education AI Starter", "templates": ["student_onboarding", "course_management", "performance_tracking"], "agents": ["education_coach", "assessment_agent"], "workflows": ["student_progress", "curriculum_delivery", "assessment_grading"]},
    "legal": {"starter_kit": "Legal AI Starter", "templates": ["case_intake", "document_review", "billing_management"], "agents": ["legal_assistant", "compliance_officer"], "workflows": ["case_management", "document_review", "compliance_check"]},
}


class IndustryMarketplace:
    def __init__(self):
        self._installations: list[dict] = []

    def list_solutions(self, industry: str | None = None) -> list[dict]:
        solutions = list(INDUSTRY_SOLUTIONS.items())
        if industry:
            solutions = [(k, v) for k, v in solutions if k == industry]
        return [{"industry": k, "starter_kit": v["starter_kit"], "templates": len(v["templates"]), "agents": len(v["agents"]), "workflows": len(v["workflows"])} for k, v in solutions]

    async def install_solution(self, industry: str) -> dict:
        solution = INDUSTRY_SOLUTIONS.get(industry)
        if not solution:
            return {"error": "Industry not found"}

        self._installations.append({"industry": industry, "installed_at": datetime.now(timezone.utc).isoformat()})
        return {"industry": industry, "starter_kit": solution["starter_kit"], "templates": len(solution["templates"]), "status": "installed"}

    def get_solution_details(self, industry: str) -> dict | None:
        return INDUSTRY_SOLUTIONS.get(industry)

    def get_installed(self) -> list[dict]:
        return self._installations[-20:]

    def get_popular_industries(self) -> list[dict]:
        counts = {}
        for inst in self._installations:
            counts[inst["industry"]] = counts.get(inst["industry"], 0) + 1
        return [{"industry": k, "installations": v} for k, v in sorted(counts.items(), key=lambda x: x[1], reverse=True)]
