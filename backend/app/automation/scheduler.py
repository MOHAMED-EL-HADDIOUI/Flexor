"""Scheduler Service — Scheduled tasks, reminders, digests."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ScheduledTask:
    id: str
    name: str
    task_type: str
    schedule: str
    parameters: dict
    last_run: str = ""
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class SchedulerService:
    def __init__(self):
        self._tasks: dict[str, ScheduledTask] = {}
        self._counter = 0

    async def schedule_task(self, name: str, task_type: str, schedule: str, parameters: dict | None = None) -> dict:
        self._counter += 1
        task = ScheduledTask(id=f"task_{self._counter}", name=name, task_type=task_type, schedule=schedule, parameters=parameters or {})
        self._tasks[task.id] = task
        return {"task_id": task.id, "name": name, "type": task_type, "schedule": schedule}

    async def run_task(self, task_id: str) -> dict:
        task = self._tasks.get(task_id)
        if not task:
            return {"error": "Task not found"}

        task.last_run = datetime.now(timezone.utc).isoformat()
        return {"task_id": task_id, "status": "completed", "last_run": task.last_run}

    def get_tasks(self) -> list[dict]:
        return [{"id": t.id, "name": t.name, "type": t.task_type, "schedule": t.schedule, "last_run": t.last_run} for t in self._tasks.values()]

    async def create_reminder(self, user_id: str, message: str, remind_at: str) -> dict:
        return await self.schedule_task(f"Reminder: {message}", "reminder", "once", {"user_id": user_id, "message": message, "remind_at": remind_at})

    async def create_digest(self, user_id: str, digest_type: str) -> dict:
        return await self.schedule_task(f"Digest: {digest_type}", "digest", "weekly", {"user_id": user_id, "digest_type": digest_type})
