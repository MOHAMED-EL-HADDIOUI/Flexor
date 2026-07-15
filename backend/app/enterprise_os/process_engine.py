"""Business Process Engine — BPMN runtime, decision engine, SLA management."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


PROCESS_TEMPLATES = {
    "procurement": {"name": "Procurement", "steps": ["Requisition", "Approval", "Vendor Selection", "PO Creation", "Delivery Tracking"]},
    "onboarding": {"name": "Employee Onboarding", "steps": ["Account Setup", "Training", "Workspace", "Check-in"]},
    "sales": {"name": "Sales Pipeline", "steps": ["Lead Capture", "Qualification", "Proposal", "Negotiation", "Close"]},
    "hr": {"name": "HR Management", "steps": ["Recruitment", "Onboarding", "Performance Review", "Offboarding"]},
    "finance": {"name": "Finance Operations", "steps": ["Invoice", "Approval", "Payment", "Reconciliation"]},
    "legal": {"name": "Legal Review", "steps": ["Draft Review", "Compliance Check", "Approval", "Sign-off"]},
    "it_ops": {"name": "IT Operations", "steps": ["Ticket", "Triage", "Resolution", "Verification"]},
    "customer_support": {"name": "Customer Support", "steps": ["Ticket", "Classification", "Resolution", "Follow-up"]},
}


class BusinessProcessEngine:
    def __init__(self):
        self._processes: dict[str, dict] = {}
        self._executions: list[dict] = []
        self._counter = 0

    async def start_process(self, template_name: str, data: dict | None = None) -> dict:
        template = PROCESS_TEMPLATES.get(template_name)
        if not template:
            return {"error": "Template not found"}

        self._counter += 1
        process = {"id": f"proc_{self._counter}", "template": template_name, "steps": template["steps"], "current_step": 0, "status": "running"}
        self._processes[process["id"]] = process
        return {"process_id": process["id"], "template": template_name, "steps": len(template["steps"])}

    async def advance_step(self, process_id: str) -> dict:
        process = self._processes.get(process_id)
        if not process:
            return {"error": "Process not found"}

        process["current_step"] += 1
        if process["current_step"] >= len(process["steps"]):
            process["status"] = "completed"
            return {"process_id": process_id, "status": "completed"}

        return {"process_id": process_id, "step": process["current_step"], "step_name": process["steps"][process["current_step"]], "status": "running"}

    def list_templates(self) -> list[dict]:
        return [{"key": k, "name": v["name"], "steps": len(v["steps"])} for k, v in PROCESS_TEMPLATES.items()]

    def list_processes(self) -> list[dict]:
        return [{"id": p["id"], "template": p["template"], "step": p["current_step"], "status": p["status"]} for p in self._processes.values()]
