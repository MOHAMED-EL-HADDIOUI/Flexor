"""Collaborative Workspace — Shared workspaces, comments, mentions, shared AI."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Workspace:
    id: str
    name: str
    owner_id: str
    members: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Comment:
    id: str
    workspace_id: str
    user_id: str
    content: str
    mentions: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CollaborativeWorkspace:
    def __init__(self):
        self._workspaces: dict[str, Workspace] = {}
        self._comments: dict[str, list[Comment]] = {}
        self._counter = 0

    async def create_workspace(self, name: str, owner_id: str) -> dict:
        self._counter += 1
        workspace = Workspace(id=f"ws_{self._counter}", name=name, owner_id=owner_id, members=[owner_id])
        self._workspaces[workspace.id] = workspace
        self._comments[workspace.id] = []
        return {"workspace_id": workspace.id, "name": name, "owner": owner_id}

    async def add_member(self, workspace_id: str, user_id: str) -> dict:
        workspace = self._workspaces.get(workspace_id)
        if not workspace:
            return {"error": "Workspace not found"}
        if user_id not in workspace.members:
            workspace.members.append(user_id)
        return {"workspace_id": workspace_id, "members": len(workspace.members)}

    async def add_comment(self, workspace_id: str, user_id: str, content: str, mentions: list[str] | None = None) -> dict:
        if workspace_id not in self._comments:
            return {"error": "Workspace not found"}
        self._counter += 1
        comment = Comment(id=f"comment_{self._counter}", workspace_id=workspace_id, user_id=user_id, content=content, mentions=mentions or [])
        self._comments[workspace_id].append(comment)
        return {"comment_id": comment.id, "mentions": comment.mentions}

    def get_comments(self, workspace_id: str, limit: int = 20) -> list[dict]:
        comments = self._comments.get(workspace_id, [])
        return [{"id": c.id, "user_id": c.user_id, "content": c.content, "mentions": c.mentions, "created_at": c.created_at.isoformat()} for c in comments[-limit:]]

    def get_workspaces(self, user_id: str) -> list[dict]:
        workspaces = [w for w in self._workspaces.values() if user_id in w.members]
        return [{"id": w.id, "name": w.name, "members": len(w.members)} for w in workspaces]

    def get_workspace(self, workspace_id: str) -> dict | None:
        workspace = self._workspaces.get(workspace_id)
        if not workspace:
            return None
        return {"id": workspace.id, "name": workspace.name, "members": workspace.members, "comments": len(self._comments.get(workspace_id, []))}
