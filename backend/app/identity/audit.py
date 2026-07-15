"""Audit Trail — Track all user and system actions."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AuditEntry:
    id: str
    user_id: str
    action: str
    resource_type: str
    resource_id: str
    details: dict
    ip_address: str = ""
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AuditTrail:
    def __init__(self):
        self._entries: list[AuditEntry] = []
        self._counter = 0

    def log(self, user_id: str, action: str, resource_type: str, resource_id: str, details: dict | None = None, ip_address: str = "") -> AuditEntry:
        self._counter += 1
        entry = AuditEntry(
            id=f"audit_{self._counter}",
            user_id=user_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            details=details or {},
            ip_address=ip_address,
        )
        self._entries.append(entry)
        return entry

    def query(self, user_id: str | None = None, action: str | None = None, resource_type: str | None = None, limit: int = 100) -> list[dict]:
        entries = self._entries
        if user_id:
            entries = [e for e in entries if e.user_id == user_id]
        if action:
            entries = [e for e in entries if e.action == action]
        if resource_type:
            entries = [e for e in entries if e.resource_type == resource_type]
        return [{"id": e.id, "user_id": e.user_id, "action": e.action, "resource": e.resource_type, "timestamp": e.timestamp.isoformat()} for e in entries[-limit:]]

    def get_stats(self) -> dict:
        actions = {}
        for e in self._entries:
            actions[e.action] = actions.get(e.action, 0) + 1
        return {"total_entries": len(self._entries), "by_action": actions}


audit_trail = AuditTrail()
