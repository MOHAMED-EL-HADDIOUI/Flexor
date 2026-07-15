"""Approval Engine — Pause workflow, ask user, collect feedback, resume execution."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ApprovalRequest:
    id: str
    workflow_id: str
    question: str
    options: list[str]
    status: str = "pending"
    response: str = ""
    responder: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ApprovalEngine:
    def __init__(self):
        self._requests: dict[str, ApprovalRequest] = {}
        self._history: list[dict] = []
        self._counter = 0

    async def request_approval(self, workflow_id: str, question: str, options: list[str] | None = None) -> dict:
        self._counter += 1
        request = ApprovalRequest(
            id=f"approval_{self._counter}",
            workflow_id=workflow_id,
            question=question,
            options=options or ["Approve", "Reject"],
        )
        self._requests[request.id] = request
        return {"approval_id": request.id, "question": question, "options": request.options}

    async def respond(self, approval_id: str, response: str, responder: str) -> dict:
        request = self._requests.get(approval_id)
        if not request:
            return {"error": "Approval not found"}
        request.status = "approved" if response.lower() in ("approve", "yes", "approved") else "rejected"
        request.response = response
        request.responder = responder

        self._history.append({
            "approval_id": approval_id,
            "workflow_id": request.workflow_id,
            "response": request.status,
            "responder": responder,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"approval_id": approval_id, "status": request.status, "response": response}

    def get_pending(self) -> list[dict]:
        return [{"id": r.id, "workflow_id": r.workflow_id, "question": r.question, "options": r.options} for r in self._requests.values() if r.status == "pending"]

    def get_history(self, limit: int = 20) -> list[dict]:
        return self._history[-limit:]

    def get_metrics(self) -> dict:
        total = len(self._requests)
        approved = len([r for r in self._requests.values() if r.status == "approved"])
        return {"total_requests": total, "approved": approved, "pending": len([r for r in self._requests.values() if r.status == "pending"])}
