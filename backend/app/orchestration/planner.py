"""Agent Planner — Break objectives into tasks and select agents."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Task:
    id: str
    description: str
    required_capabilities: list[str]
    priority: str = "normal"
    status: str = "pending"
    assigned_to: str | None = None
    result: dict[str, Any] = field(default_factory=dict)


class AgentPlanner:
    def __init__(self):
        self._tasks: list[Task] = []
        self._task_counter = 0

    def create_plan(self, objective: str,分解: list[dict]) -> list[Task]:
        tasks = []
        for task_def in 分解:
            self._task_counter += 1
            task = Task(
                id=f"task_{self._task_counter}",
                description=task_def.get("description", ""),
                required_capabilities=task_def.get("capabilities", []),
                priority=task_def.get("priority", "normal"),
            )
            tasks.append(task)
            self._tasks.append(task)
        return tasks

    def assign_task(self, task_id: str, agent_id: str):
        for task in self._tasks:
            if task.id == task_id:
                task.assigned_to = agent_id
                task.status = "assigned"
                break

    def complete_task(self, task_id: str, result: dict):
        for task in self._tasks:
            if task.id == task_id:
                task.status = "completed"
                task.result = result
                break

    def get_pending_tasks(self) -> list[dict]:
        return [{"id": t.id, "description": t.description, "capabilities": t.required_capabilities, "priority": t.priority} for t in self._tasks if t.status == "pending"]

    def get_completed_tasks(self) -> list[dict]:
        return [{"id": t.id, "description": t.description, "assigned_to": t.assigned_to, "result": t.result} for t in self._tasks if t.status == "completed"]

    def evaluate_completion(self) -> dict:
        total = len(self._tasks)
        completed = len([t for t in self._tasks if t.status == "completed"])
        return {"total": total, "completed": completed, "completion_rate": round(completed / max(total, 1) * 100, 1)}
