"""Industry Twin Factory — Sector-specific digital twins."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


INDUSTRY_TWINS = {
    "hospital": {"kpis": ["patient_throughput", "bed_occupancy", "staff_utilization", "readmission_rate"], "simulation": ["patient_flow", "staff_scheduling", "resource_allocation"]},
    "factory": {"kpis": ["oee", "defect_rate", "throughput", "downtime"], "simulation": ["production_planning", "maintenance_scheduling", "quality_control"]},
    "retail_store": {"kpis": ["sales_per_sqft", "inventory_turnover", "conversion_rate", "customer_satisfaction"], "simulation": ["demand_forecasting", "staff_optimization", "promotion_testing"]},
    "university": {"kpis": ["enrollment_rate", "graduation_rate", "student_satisfaction", "research_output"], "simulation": ["course_scheduling", "resource_allocation", "student_flow"]},
    "bank": {"kpis": ["loan_approval_rate", "customer_satisfaction", "fraud_detection", "compliance_score"], "simulation": ["risk_assessment", "portfolio_optimization", "customer_scoring"]},
    "government_agency": {"kpis": ["service_delivery_time", "citizen_satisfaction", "budget_utilization", "compliance_score"], "simulation": ["process_optimization", "resource_allocation", "citizen_flow"]},
}


class IndustryTwinFactory:
    def __init__(self):
        self._twins: dict[str, dict] = {}

    def create_twin(self, industry: str, organization_data: dict | None = None) -> dict:
        twin_config = INDUSTRY_TWINS.get(industry)
        if not twin_config:
            return {"error": f"No twin template for {industry}"}

        twin_id = f"twin_{industry}_{len(self._twins) + 1}"
        self._twins[twin_id] = {"industry": industry, "config": twin_config, "data": organization_data or {}, "created_at": datetime.now(timezone.utc).isoformat()}

        return {"twin_id": twin_id, "industry": industry, "kpis": twin_config["kpis"], "simulations": twin_config["simulation"]}

    async def simulate(self, twin_id: str, scenario: dict) -> dict:
        twin = self._twins.get(twin_id)
        if not twin:
            return {"error": "Twin not found"}

        return {
            "twin_id": twin_id,
            "scenario": scenario,
            "predicted_outcome": {"efficiency": 85, "cost_reduction": 15, "time_savings": 20},
            "confidence": 0.75,
        }

    def list_twins(self) -> list[dict]:
        return [{"id": k, "industry": v["industry"], "created": v["created_at"]} for k, v in self._twins.items()]

    def get_industry_templates(self) -> list[dict]:
        return [{"industry": k, "kpis": v["kpis"], "simulations": v["simulation"]} for k, v in INDUSTRY_TWINS.items()]
