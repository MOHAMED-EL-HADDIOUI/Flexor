"""RBAC — Role-Based Access Control for organizations."""
from enum import Enum
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.organization import TeamMember, TeamRole


class Permission(str, Enum):
    READ = "read"
    WRITE = "write"
    ADMIN = "admin"


ROLE_PERMISSIONS = {
    TeamRole.admin: [Permission.READ, Permission.WRITE, Permission.ADMIN],
    TeamRole.lead: [Permission.READ, Permission.WRITE],
    TeamRole.member: [Permission.READ, Permission.WRITE],
}


async def check_permission(db: AsyncSession, user_id: str, team_id: str, required_permission: Permission) -> bool:
    result = await db.execute(
        select(TeamMember).where(TeamMember.user_id == user_id, TeamMember.team_id == team_id)
    )
    member = result.scalar_one_or_none()
    if not member:
        return False

    role_permissions = ROLE_PERMISSIONS.get(member.role, [])
    return required_permission in role_permissions


async def require_permission(db: AsyncSession, user_id: str, team_id: str, required_permission: Permission):
    if not await check_permission(db, user_id, team_id, required_permission):
        raise HTTPException(status_code=403, detail=f"Requires {required_permission.value} permission")
