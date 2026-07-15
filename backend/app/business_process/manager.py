"""Business Process Manager — Pre-built business process templates."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


PROCESS_TEMPLATES = {
    "employee_onboarding": {"name": "Employee Onboarding", "steps": ["Create account", "Assign training", "Setup workspace", "Schedule check-in"], "category": "hr"},
    "incident_management": {"name": "Incident Management", "steps": ["Detect incident", "Notify team", "Investigate", "Resolve", "Post-mortem"], "category": "operations"},
    "customer_support": {"name": "Customer Support", "steps": ["Receive ticket", "Classify issue", "Assign agent", "Resolve", "Follow up"], "category": "support"},
    "document_approval": {"name": "Document Approval", "steps": ["Submit document", "Review", "Approve/Reject", "Notify"], "category": "operations"},
    "sprint_planning": {"name": "Sprint Planning", "steps": ["Review backlog", "Estimate stories", "Plan sprint", "Assign tasks"], "category": "engineering"},
    "meeting_followup": {"name": "Meeting Follow-up", "steps": ["Summarize meeting", "Extract action items", "Assign owners", "Schedule follow-up"], "category": "productivity"},
    "knowledge_publishing": {"name": "Knowledge Publishing", "steps": ["Draft content", "Review", "Approve", "Publish", "Notify team"], "category": "knowledge"},
    "release_management": {"name": "Release Management", "steps": ["Code freeze", "QA testing", "Staging deploy", "Production deploy", "Post-release monitoring"], "category": "engineering"},
}


@dataclass
class ProcessInstance:
    id: str
    template_name: str
    status: str = "running"
    current_step: int = 0
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class BusinessProcessManager:
    def __init__(self):
        self._instances: dict[str, ProcessInstance] = {}
        self._counter = 0

    async def start_process(self, template_name: str, data: dict | None = None) -> dict:
        template = PROCESS_TEMPLATES.get(template_name)
        if not template:
            return {"error": "Template not found"}

        self._counter += 1
        instance = ProcessInstance(id=f"proc_{self._counter}", template_name=template_name)
        self._instances[instance.id] = instance
        return {"process_id": instance.id, "template": template_name, "steps": len(template["steps"])}

    async def advance_step(self, process_id: str) -> dict:
        instance = self._instances.get(process_id)
        if not instance:
            return {"error": "Process not found"}

        template = PROCESS_TEMPLATES.get(instance.template_name, {})
        steps = template.get("steps", [])
        instance.current_step += 1

        if instance.current_step >= len(steps):
            instance.status = "completed"
            return {"process_id": process_id, "status": "completed"}

        return {"process_id": process_id, "current_step": instance.current_step, "step_name": steps[instance.current_step], "status": "running"}

    def list_templates(self) -> list[dict]:
        return [{"key": k, "name": v["name"], "steps": len(v["steps"]), "category": v["category"]} for k, v in PROCESS_TEMPLATES.items()]

    def get_instances(self) -> list[dict]:
        return [{"id": i.id, "template": i.template_name, "step": i.current_step, "status": i.status} for i in self._instances.values()]
