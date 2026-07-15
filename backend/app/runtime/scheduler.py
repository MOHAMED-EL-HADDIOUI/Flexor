"""Runtime Scheduler — Execution queue, priorities, dependencies, timeouts."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ScheduledTask:
    id: str
    task_type: str
    priority: int
    dependencies: list[str]
    timeout_seconds: int
    status: str = "pending"
    scheduled_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class RuntimeScheduler:
    def __init__(self):
        self._queue: list[ScheduledTask] = []
        self._running: dict[str, ScheduledTask] = {}
        self._completed: list[str] = []
        self._counter = 0

    def enqueue(self, task_type: str, priority: int = 5, dependencies: list[str] | None = None, timeout_seconds: int = 300) -> str:
        self._counter += 1
        task_id = f"task_{self._counter}"
        task = ScheduledTask(id=task_id, task_type=task_type, priority=priority, dependencies=dependencies or [], timeout_seconds=timeout_seconds)
        self._queue.append(task)
        self._queue.sort(key=lambda t: t.priority, reverse=True)
        return task_id

    def get_next(self) -> ScheduledTask | None:
        for task in self._queue:
            if all(dep in self._completed for dep in task.dependencies):
                return task
        return None

    def start_task(self, task_id: str):
        task = next((t for t in self._queue if t.id == task_id), None)
        if task:
            task.status = "running"
            self._running[task_id] = task
            self._queue.remove(task)

    def complete_task(self, task_id: str):
        if task_id in self._running:
            del self._running[task_id]
            self._completed.append(task_id)

    def get_queue(self) -> list[dict]:
        return [{"id": t.id, "type": t.task_type, "priority": t.priority, "dependencies": t.dependencies} for t in self._queue]

    def get_running(self) -> list[dict]:
        return [{"id": t.id, "type": t.task_type, "started": t.scheduled_at.isoformat()} for t in self._running.values()]

    def get_metrics(self) -> dict:
        return {"queued": len(self._queue), "running": len(self._running), "completed": len(self._completed)}
