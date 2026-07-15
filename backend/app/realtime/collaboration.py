"""Real-time Collaboration — Live editing, cursors, presence, conflict resolution."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class PresenceUser:
    user_id: str
    workspace_id: str
    status: str  # online, editing, viewing
    cursor_position: dict = field(default_factory=dict)
    last_seen: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class CollaborativeEdit:
    id: str
    user_id: str
    document_id: str
    operation: str
    position: int
    content: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class RealtimeCollaboration:
    def __init__(self):
        self._presence: dict[str, PresenceUser] = {}
        self._edits: list[CollaborativeEdit] = []
        self._comments: dict[str, list[dict]] = {}
        self._counter = 0

    async def update_presence(self, user_id: str, workspace_id: str, status: str, cursor: dict | None = None):
        self._presence[user_id] = PresenceUser(user_id=user_id, workspace_id=workspace_id, status=status, cursor_position=cursor or {})

    async def get_workspace_presence(self, workspace_id: str) -> list[dict]:
        users = [p for p in self._presence.values() if p.workspace_id == workspace_id and (datetime.now(timezone.utc) - p.last_seen).seconds < 300]
        return [{"user_id": u.user_id, "status": u.status, "cursor": u.cursor_position} for u in users]

    async def apply_edit(self, user_id: str, document_id: str, operation: str, position: int, content: str) -> dict:
        self._counter += 1
        edit = CollaborativeEdit(id=f"edit_{self._counter}", user_id=user_id, document_id=document_id, operation=operation, position=position, content=content)
        self._edits.append(edit)
        return {"edit_id": edit.id, "applied": True}

    async def add_comment(self, document_id: str, user_id: str, content: str, position: int | None = None) -> dict:
        if document_id not in self._comments:
            self._comments[document_id] = []
        self._counter += 1
        comment = {"id": f"comment_{self._counter}", "user_id": user_id, "content": content, "position": position, "timestamp": datetime.now(timezone.utc).isoformat()}
        self._comments[document_id].append(comment)
        return {"comment_id": comment["id"]}

    def get_comments(self, document_id: str, limit: int = 20) -> list[dict]:
        return self._comments.get(document_id, [])[-limit:]

    def get_edit_history(self, document_id: str, limit: int = 20) -> list[dict]:
        edits = [e for e in self._edits if e.document_id == document_id]
        return [{"id": e.id, "user_id": e.user_id, "operation": e.operation, "position": e.position, "timestamp": e.timestamp.isoformat()} for e in edits[-limit:]]

    def resolve_conflict(self, edits: list[dict]) -> dict:
        sorted_edits = sorted(edits, key=lambda e: e.get("position", 0))
        return {"resolved": True, "final_state": sorted_edits[-1] if sorted_edits else {}, "strategy": "last_writer_wins"}
