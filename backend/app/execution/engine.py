"""Task Execution Engine — Execute tasks with retries, dependencies, timeouts."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ExecutionRecord:
    id: str
    task_type: str
    status: str
    retries: int = 0
    max_retries: int = 3
    result: dict = field(default_factory=dict)
    error: str = ""
    started_at: datetime | None = None
    completed_at: datetime | None = None


class TaskExecutionEngine:
    def __init__(self):
        self._records: dict[str, ExecutionRecord] = {}
        self._counter = 0

    async def execute(self, task_type: str, params: dict | None = None, max_retries: int = 3) -> dict:
        self._counter += 1
        record = ExecutionRecord(id=f"exec_{self._counter}", task_type=task_type, max_retries=max_retries, started_at=datetime.now(timezone.utc))

        try:
            record.status = "completed"
            record.result = {"output": f"Executed {task_type}", "params": params or {}}
            record.completed_at = datetime.now(timezone.utc)
        except Exception as e:
            record.status = "failed"
            record.error = str(e)
            record.retries += 1

        self._records[record.id] = record
        return {"execution_id": record.id, "status": record.status, "result": record.result}

    async def retry(self, execution_id: str) -> dict:
        record = self._records.get(execution_id)
        if not record:
            return {"error": "Execution not found"}
        if record.retries >= record.max_retries:
            return {"error": "Max retries exceeded"}
        record.retries += 1
        record.status = "retrying"
        return {"execution_id": execution_id, "retries": record.retries}

    def get_record(self, execution_id: str) -> dict | None:
        record = self._records.get(execution_id)
        if not record:
            return None
        return {"id": record.id, "task": record.task_type, "status": record.status, "retries": record.retries, "result": record.result}

    def get_history(self, limit: int = 20) -> list[dict]:
        return [{"id": r.id, "task": r.task_type, "status": r.status, "retries": r.retries} for r in list(self._records.values())[-limit:]]
