"""Team Workspace Manager — Organizations, departments, projects, workspaces, invitations."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class TeamWorkspace:
    id: str
    name: str
    organization_id: str
    owner_id: str
    members: list[str] = field(default_factory=list)
    roles: dict[str, str] = field(default_factory=dict)
    template: str = "default"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Invitation:
    id: str
    workspace_id: str
    email: str
    role: str
    status: str = "pending"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class TeamWorkspaceManager:
    def __init__(self):
        self._workspaces: dict[str, TeamWorkspace] = {}
        self._invitations: list[Invitation] = []
        self._counter = 0

    async def create_workspace(self, name: str, organization_id: str, owner_id: str, template: str = "default") -> dict:
        self._counter += 1
        workspace = TeamWorkspace(id=f"ws_{self._counter}", name=name, organization_id=organization_id, owner_id=owner_id, members=[owner_id], roles={owner_id: "admin"}, template=template)
        self._workspaces[workspace.id] = workspace
        return {"workspace_id": workspace.id, "name": name, "owner": owner_id}

    async def invite_member(self, workspace_id: str, email: str, role: str = "member") -> dict:
        workspace = self._workspaces.get(workspace_id)
        if not workspace:
            return {"error": "Workspace not found"}
        self._counter += 1
        invitation = Invitation(id=f"inv_{self._counter}", workspace_id=workspace_id, email=email, role=role)
        self._invitations.append(invitation)
        return {"invitation_id": invitation.id, "email": email, "role": role}

    async def accept_invitation(self, invitation_id: str, user_id: str) -> dict:
        invitation = next((i for i in self._invitations if i.id == invitation_id), None)
        if not invitation:
            return {"error": "Invitation not found"}
        workspace = self._workspaces.get(invitation.workspace_id)
        if workspace and user_id not in workspace.members:
            workspace.members.append(user_id)
            workspace.roles[user_id] = invitation.role
        invitation.status = "accepted"
        return {"workspace_id": invitation.workspace_id, "role": invitation.role}

    def get_workspace(self, workspace_id: str) -> dict | None:
        ws = self._workspaces.get(workspace_id)
        if not ws:
            return None
        return {"id": ws.id, "name": ws.name, "members": len(ws.members), "roles": ws.roles, "template": ws.template}

    def get_user_workspaces(self, user_id: str) -> list[dict]:
        workspaces = [w for w in self._workspaces.values() if user_id in w.members]
        return [{"id": w.id, "name": w.name, "members": len(w.members), "role": w.roles.get(user_id, "member")} for w in workspaces]

    def get_pending_invitations(self, workspace_id: str) -> list[dict]:
        invitations = [i for i in self._invitations if i.workspace_id == workspace_id and i.status == "pending"]
        return [{"id": i.id, "email": i.email, "role": i.role} for i in invitations]

    def get_workspace_stats(self) -> dict:
        return {"total_workspaces": len(self._workspaces), "total_invitations": len(self._invitations), "pending": len([i for i in self._invitations if i.status == "pending"])}
