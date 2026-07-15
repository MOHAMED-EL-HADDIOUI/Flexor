"""Enterprise Admin — Organization management and analytics."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Organization:
    id: str
    name: str
    tier: str = "free"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Team:
    id: str
    org_id: str
    name: str
    member_count: int = 0


@dataclass
class Role:
    id: str
    name: str
    permissions: list[str] = field(default_factory=list)


class EnterpriseAdmin:
    def __init__(self):
        self._orgs: dict[str, Organization] = {}
        self._teams: dict[str, Team] = {}
        self._roles: dict[str, Role] = {
            "platform_admin": Role(id="platform_admin", name="Platform Admin", permissions=["read", "write", "admin", "manage_users", "manage_orgs"]),
            "researcher": Role(id="researcher", name="Researcher", permissions=["read", "write", "view_experiments", "view_analytics"]),
            "coach": Role(id="coach", name="Coach", permissions=["read", "write", "coach_users", "view_profiles"]),
            "org_manager": Role(id="org_manager", name="Organization Manager", permissions=["read", "write", "manage_team", "view_org_analytics"]),
            "user": Role(id="user", name="User", permissions=["read", "write_own"]),
        }

    def create_org(self, org_id: str, name: str, tier: str = "free") -> Organization:
        org = Organization(id=org_id, name=name, tier=tier)
        self._orgs[org_id] = org
        return org

    def create_team(self, team_id: str, org_id: str, name: str) -> Team:
        team = Team(id=team_id, org_id=org_id, name=name)
        self._teams[team_id] = team
        return team

    def get_role(self, role_id: str) -> Role | None:
        return self._roles.get(role_id)

    def check_permission(self, role_id: str, permission: str) -> bool:
        role = self._roles.get(role_id)
        if not role:
            return False
        return permission in role.permissions

    def get_org_analytics(self, org_id: str) -> dict:
        teams = [t for t in self._teams.values() if t.org_id == org_id]
        return {
            "org_id": org_id,
            "teams": len(teams),
            "total_members": sum(t.member_count for t in teams),
        }

    def get_usage_analytics(self, org_id: str) -> dict:
        return {"org_id": org_id, "active_users": 0, "challenges_completed": 0, "avg_score": 0}
