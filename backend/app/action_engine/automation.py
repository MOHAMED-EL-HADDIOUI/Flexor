"""Workflow Automation Engine — Business, personal, organizational workflows."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Workflow:
    id: str
    name: str
    workflow_type: str  # business, personal, organizational
    steps: list[dict]
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class WorkflowAutomationEngine:
    def __init__(self):
        self._workflows: dict[str, Workflow] = {}
        self._executions: list[dict] = []
        self._counter = 0

    def create_workflow(self, name: str, workflow_type: str, steps: list[dict]) -> Workflow:
        self._counter += 1
        workflow = Workflow(id=f"wf_{self._counter}", name=name, workflow_type=workflow_type, steps=steps)
        self._workflows[workflow.id] = workflow
        return workflow

    async def execute_workflow(self, workflow_id: str, input_data: dict) -> dict:
        workflow = self._workflows.get(workflow_id)
        if not workflow:
            return {"error": "Workflow not found"}

        results = []
        current_data = input_data
        for i, step in enumerate(workflow.steps):
            results.append({"step": i, "name": step.get("name", f"step_{i}"), "status": "completed"})
            current_data = {**current_data, **step.get("output", {})}

        self._executions.append({
            "workflow_id": workflow_id,
            "steps_completed": len(results),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"workflow_id": workflow_id, "status": "completed", "steps_completed": len(results)}

    def list_workflows(self, workflow_type: str | None = None) -> list[dict]:
        workflows = list(self._workflows.values())
        if workflow_type:
            workflows = [w for w in workflows if w.workflow_type == workflow_type]
        return [{"id": w.id, "name": w.name, "type": w.workflow_type, "steps": len(w.steps), "status": w.status} for w in workflows]

    def get_executions(self) -> list[dict]:
        return self._executions[-20:]
