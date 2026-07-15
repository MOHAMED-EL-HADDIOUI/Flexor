"""Distributed Scheduler — Multi-node task scheduling with failover."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ScheduledExecution:
    id: str
    task: str
    node_id: str | None = None
    status: str = "pending"
    priority: int = 5
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DistributedScheduler:
    def __init__(self):
        self._queue: list[ScheduledExecution] = []
        self._running: dict[str, ScheduledExecution] = {}
        self._completed: list[dict] = []
        self._counter = 0

    def schedule(self, task: str, priority: int = 5) -> str:
        self._counter += 1
        execution = ScheduledExecution(id=f"exec_{self._counter}", task=task, priority=priority)
        self._queue.append(execution)
        self._queue.sort(key=lambda e: e.priority, reverse=True)
        return execution.id

    def assign_to_node(self, execution_id: str, node_id: str):
        execution = next((e for e in self._queue if e.id == execution_id), None)
        if execution:
            execution.node_id = node_id
            execution.status = "assigned"

    def start_execution(self, execution_id: str):
        execution = next((e for e in self._queue if e.id == execution_id), None)
        if execution:
            execution.status = "running"
            self._running[execution_id] = execution
            self._queue.remove(execution)

    def complete_execution(self, execution_id: str, result: dict | None = None):
        if execution_id in self._running:
            execution = self._running.pop(execution_id)
            self._completed.append({"id": execution.id, "task": execution.task, "node": execution.node_id, "result": result or {}, "timestamp": datetime.now(timezone.utc).isoformat()})

    def failover(self, execution_id: str, new_node_id: str) -> dict:
        execution = next((e for e in self._queue if e.id == execution_id), None)
        if execution:
            old_node = execution.node_id
            execution.node_id = new_node_id
            return {"execution_id": execution_id, "old_node": old_node, "new_node": new_node_id}
        return {"error": "Execution not found"}

    def get_queue(self) -> list[dict]:
        return [{"id": e.id, "task": e.task, "node": e.node_id, "priority": e.priority, "status": e.status} for e in self._queue]

    def get_running(self) -> list[dict]:
        return [{"id": e.id, "task": e.task, "node": e.node_id} for e in self._running.values()]

    def get_metrics(self) -> dict:
        return {"queued": len(self._queue), "running": len(self._running), "completed": len(self._completed)}
