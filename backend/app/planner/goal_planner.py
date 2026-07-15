"""Goal Planner — Break objectives into tasks, decompose, assign agents."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class PlanStep:
    id: str
    description: str
    agent_type: str
    dependencies: list[str]
    estimated_duration: int


class GoalPlanner:
    def __init__(self):
        self._plans: dict[str, list[PlanStep]] = {}

    async def create_plan(self, objective: str, context: dict | None = None) -> dict:
        steps = self._decompose_objective(objective, context or {})
        plan_id = f"plan_{len(self._plans) + 1}"
        self._plans[plan_id] = steps

        return {
            "plan_id": plan_id,
            "objective": objective,
            "steps": len(steps),
            "tasks": [{"id": s.id, "description": s.description, "agent": s.agent_type, "duration": s.estimated_duration} for s in steps],
        }

    def _decompose_objective(self, objective: str, context: dict) -> list[PlanStep]:
        steps = []
        objective_lower = objective.lower()

        if "report" in objective_lower:
            steps = [
                PlanStep(id="step_1", description="Gather data from sources", agent_type="analytics", dependencies=[], estimated_duration=300),
                PlanStep(id="step_2", description="Analyze data and generate insights", agent_type="analytics", dependencies=["step_1"], estimated_duration=600),
                PlanStep(id="step_3", description="Draft report content", agent_type="documentation", dependencies=["step_2"], estimated_duration=900),
                PlanStep(id="step_4", description="Review and finalize report", agent_type="review", dependencies=["step_3"], estimated_duration=300),
            ]
        elif "research" in objective_lower:
            steps = [
                PlanStep(id="step_1", description="Define research questions", agent_type="research", dependencies=[], estimated_duration=300),
                PlanStep(id="step_2", description="Gather information", agent_type="research", dependencies=["step_1"], estimated_duration=900),
                PlanStep(id="step_3", description="Analyze findings", agent_type="analytics", dependencies=["step_2"], estimated_duration=600),
                PlanStep(id="step_4", description="Document conclusions", agent_type="documentation", dependencies=["step_3"], estimated_duration=600),
            ]
        else:
            steps = [
                PlanStep(id="step_1", description="Analyze requirements", agent_type="research", dependencies=[], estimated_duration=300),
                PlanStep(id="step_2", description="Execute main task", agent_type="general", dependencies=["step_1"], estimated_duration=600),
                PlanStep(id="step_3", description="Review and validate", agent_type="review", dependencies=["step_2"], estimated_duration=300),
            ]

        return steps

    async def get_plan(self, plan_id: str) -> dict | None:
        steps = self._plans.get(plan_id)
        if not steps:
            return None
        return {"plan_id": plan_id, "steps": [{"id": s.id, "description": s.description, "agent": s.agent_type, "dependencies": s.dependencies} for s in steps]}

    def list_plans(self) -> list[dict]:
        return [{"plan_id": pid, "steps": len(steps)} for pid, steps in self._plans.items()]
