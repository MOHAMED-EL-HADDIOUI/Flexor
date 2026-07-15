"""Autonomous Action Planner — Convert decisions into actions, coordinate execution."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ActionPlan:
    id: str
    decision: str
    steps: list[dict]
    assigned_to: list[str]
    status: str = "planned"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AutonomousActionPlanner:
    def __init__(self):
        self._plans: list[ActionPlan] = []
        self._executions: list[dict] = []
        self._counter = 0

    async def create_plan(self, decision: str, steps: list[dict], assignees: list[str]) -> dict:
        self._counter += 1
        plan = ActionPlan(
            id=f"plan_{self._counter}",
            decision=decision,
            steps=steps,
            assigned_to=assignees,
        )
        self._plans.append(plan)
        return {"plan_id": plan.id, "steps": len(steps), "assignees": len(assignees)}

    async def execute_step(self, plan_id: str, step_index: int, result: dict) -> dict:
        plan = next((p for p in self._plans if p.id == plan_id), None)
        if not plan:
            return {"error": "Plan not found"}

        if 0 <= step_index < len(plan.steps):
            plan.steps[step_index]["status"] = "completed"
            plan.steps[step_index]["result"] = result

        all_completed = all(s.get("status") == "completed" for s in plan.steps)
        if all_completed:
            plan.status = "completed"

        self._executions.append({
            "plan_id": plan_id,
            "step": step_index,
            "result": result,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"step_completed": step_index, "plan_status": plan.status}

    async def track_execution(self, plan_id: str) -> dict:
        plan = next((p for p in self._plans if p.id == plan_id), None)
        if not plan:
            return {"error": "Plan not found"}

        completed = len([s for s in plan.steps if s.get("status") == "completed"])
        return {
            "plan_id": plan_id,
            "total_steps": len(plan.steps),
            "completed_steps": completed,
            "progress": round(completed / max(len(plan.steps), 1) * 100, 1),
            "status": plan.status,
        }

    def get_plans(self) -> list[dict]:
        return [{"id": p.id, "decision": p.decision, "steps": len(p.steps), "status": p.status} for p in self._plans[-20:]]
