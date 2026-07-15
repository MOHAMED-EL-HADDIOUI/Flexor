"""Workflow Engine — Recurring workflows, scheduled AI jobs, automation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Workflow:
    id: str
    name: str
    user_id: str
    steps: list[dict]
    schedule: str  # daily, weekly, manual
    last_run: str = ""
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class WorkflowEngine:
    def __init__(self):
        self._workflows: dict[str, Workflow] = {}
        self._executions: list[dict] = []
        self._counter = 0

    async def create_workflow(self, name: str, user_id: str, steps: list[dict], schedule: str = "manual") -> dict:
        self._counter += 1
        workflow = Workflow(id=f"wf_{self._counter}", name=name, user_id=user_id, steps=steps, schedule=schedule)
        self._workflows[workflow.id] = workflow
        return {"workflow_id": workflow.id, "name": name, "steps": len(steps), "schedule": schedule}

    async def execute_workflow(self, workflow_id: str) -> dict:
        workflow = self._workflows.get(workflow_id)
        if not workflow:
            return {"error": "Workflow not found"}

        results = []
        for i, step in enumerate(workflow.steps):
            results.append({"step": i + 1, "name": step.get("name", f"step_{i+1}"), "status": "completed"})

        workflow.last_run = datetime.now(timezone.utc).isoformat()
        self._executions.append({
            "workflow_id": workflow_id,
            "steps_completed": len(results),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"workflow_id": workflow_id, "status": "completed", "steps_completed": len(results)}

    def get_workflows(self, user_id: str) -> list[dict]:
        workflows = [w for w in self._workflows.values() if w.user_id == user_id]
        return [{"id": w.id, "name": w.name, "steps": len(w.steps), "schedule": w.schedule, "last_run": w.last_run} for w in workflows]

    def get_executions(self, limit: int = 20) -> list[dict]:
        return self._executions[-limit:]
