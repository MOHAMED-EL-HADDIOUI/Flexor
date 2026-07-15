"""Agent Orchestrator — Multi-agent workflows, task delegation, execution queues."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class OrchestratedTask:
    id: str
    agent_id: str
    task: str
    status: str = "pending"
    result: dict = field(default_factory=dict)


class AgentOrchestrator:
    def __init__(self):
        self._tasks: list[OrchestratedTask] = []
        self._execution_logs: list[dict] = []
        self._counter = 0

    async def delegate_task(self, agent_id: str, task: str, priority: str = "normal") -> dict:
        self._counter += 1
        orchestrated = OrchestratedTask(id=f"otask_{self._counter}", agent_id=agent_id, task=task)
        self._tasks.append(orchestrated)
        return {"task_id": orchestrated.id, "agent_id": agent_id, "status": "queued"}

    async def execute_queue(self) -> dict:
        executed = 0
        for task in self._tasks:
            if task.status == "pending":
                task.status = "completed"
                task.result = {"output": f"Completed: {task.task}"}
                self._execution_logs.append({"task_id": task.id, "agent_id": task.agent_id, "status": "completed", "timestamp": datetime.now(timezone.utc).isoformat()})
                executed += 1
        return {"executed": executed, "remaining": len([t for t in self._tasks if t.status == "pending"])}

    def get_tasks(self, status: str | None = None) -> list[dict]:
        tasks = self._tasks
        if status:
            tasks = [t for t in tasks if t.status == status]
        return [{"id": t.id, "agent_id": t.agent_id, "task": t.task, "status": t.status} for t in tasks]

    def get_execution_logs(self, limit: int = 20) -> list[dict]:
        return self._execution_logs[-limit:]
