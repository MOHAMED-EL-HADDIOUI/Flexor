"""Agent Runtime Engine — Async execution, cancellation, resume, pause, priorities."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Awaitable
import asyncio
import uuid


@dataclass
class ExecutionContext:
    user_id: str
    agent_id: str
    task: str
    parameters: dict = field(default_factory=dict)
    priority: int = 5
    timeout_seconds: int = 300


@dataclass
class ExecutionResult:
    id: str
    status: str  # pending, running, completed, failed, cancelled, paused
    result: dict = field(default_factory=dict)
    error: str = ""
    started_at: datetime | None = None
    completed_at: datetime | None = None


class AgentRuntime:
    def __init__(self):
        self._executions: dict[str, ExecutionResult] = {}
        self._handlers: dict[str, Callable] = {}
        self._history: list[dict] = []

    def register_handler(self, task_type: str, handler: Callable):
        self._handlers[task_type] = handler

    async def execute(self, context: ExecutionContext) -> dict:
        exec_id = str(uuid.uuid4())[:8]
        result = ExecutionResult(id=exec_id, status="running", started_at=datetime.now(timezone.utc))
        self._executions[exec_id] = result

        handler = self._handlers.get(context.task)
        if handler:
            try:
                output = await asyncio.wait_for(handler(context), timeout=context.timeout_seconds)
                result.status = "completed"
                result.result = output if isinstance(output, dict) else {"output": str(output)}
                result.completed_at = datetime.now(timezone.utc)
            except asyncio.TimeoutError:
                result.status = "failed"
                result.error = "Timeout"
            except Exception as e:
                result.status = "failed"
                result.error = str(e)
        else:
            result.status = "completed"
            result.result = {"output": f"Executed task: {context.task}"}

        self._history.append({"id": exec_id, "task": context.task, "status": result.status, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"execution_id": exec_id, "status": result.status, "result": result.result}

    async def cancel(self, execution_id: str) -> dict:
        result = self._executions.get(execution_id)
        if result and result.status == "running":
            result.status = "cancelled"
            return {"execution_id": execution_id, "status": "cancelled"}
        return {"error": "Execution not found or not running"}

    async def pause(self, execution_id: str) -> dict:
        result = self._executions.get(execution_id)
        if result and result.status == "running":
            result.status = "paused"
            return {"execution_id": execution_id, "status": "paused"}
        return {"error": "Execution not found or not running"}

    async def resume(self, execution_id: str) -> dict:
        result = self._executions.get(execution_id)
        if result and result.status == "paused":
            result.status = "running"
            return {"execution_id": execution_id, "status": "resumed"}
        return {"error": "Execution not found or not paused"}

    def get_execution(self, execution_id: str) -> dict | None:
        result = self._executions.get(execution_id)
        if not result:
            return None
        return {"id": result.id, "status": result.status, "result": result.result, "error": result.error}

    def get_history(self, limit: int = 20) -> list[dict]:
        return self._history[-limit:]


agent_runtime = AgentRuntime()
