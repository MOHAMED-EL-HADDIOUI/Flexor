"""RBAC Service — Role-based access control."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Role:
    name: str
    permissions: list[str]
    description: str = ""


@dataclass
class UserRole:
    user_id: str
    role_name: str
    resource_type: str = "global"


DEFAULT_ROLES = {
    "super_admin": Role(name="super_admin", permissions=["*"], description="Full system access"),
    "admin": Role(name="admin", permissions=["read", "write", "manage_users", "manage_orgs"], description="Organization admin"),
    "manager": Role(name="manager", permissions=["read", "write", "manage_team"], description="Team manager"),
    "member": Role(name="member", permissions=["read", "write_own"], description="Regular member"),
    "viewer": Role(name="viewer", permissions=["read"], description="Read-only access"),
}


class RBACService:
    def __init__(self):
        self._roles: dict[str, Role] = dict(DEFAULT_ROLES)
        self._user_roles: list[UserRole] = []

    def create_role(self, name: str, permissions: list[str], description: str = "") -> Role:
        role = Role(name=name, permissions=permissions, description=description)
        self._roles[name] = role
        return role

    def assign_role(self, user_id: str, role_name: str, resource_type: str = "global"):
        self._user_roles.append(UserRole(user_id=user_id, role_name=role_name, resource_type=resource_type))

    def check_permission(self, user_id: str, permission: str, resource_type: str = "global") -> bool:
        for ur in self._user_roles:
            if ur.user_id == user_id and (ur.resource_type == resource_type or ur.resource_type == "global"):
                role = self._roles.get(ur.role_name)
                if role and ("*" in role.permissions or permission in role.permissions):
                    return True
        return False

    def get_user_roles(self, user_id: str) -> list[str]:
        return list(set(ur.role_name for ur in self._user_roles if ur.user_id == user_id))

    def list_roles(self) -> list[dict]:
        return [{"name": r.name, "permissions": r.permissions, "description": r.description} for r in self._roles.values()]

    def list_user_roles(self, user_id: str | None = None) -> list[dict]:
        roles = self._user_roles
        if user_id:
            roles = [r for r in roles if r.user_id == user_id]
        return [{"user_id": r.user_id, "role": r.role_name, "resource": r.resource_type} for r in roles]
