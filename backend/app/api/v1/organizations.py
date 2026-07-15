from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.models.organization import Organization, Team, TeamMember
from app.models.challenge import ChallengeAttempt, AttemptStatus

router = APIRouter()


class OrgCreate(BaseModel):
    name: str


class OrgResponse(BaseModel):
    id: str
    name: str
    slug: str
    subscription_tier: str

    model_config = {"from_attributes": True}


@router.post("", response_model=OrgResponse)
async def create_organization(
    data: OrgCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    slug = data.name.lower().replace(" ", "-").replace(".", "")
    existing = await db.execute(select(Organization).where(Organization.slug == slug))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Organization name already taken")

    org = Organization(name=data.name, slug=slug, owner_id=user.id)
    db.add(org)
    await db.flush()

    team = Team(name="General", organization_id=org.id)
    db.add(team)
    await db.flush()

    member = TeamMember(team_id=team.id, user_id=user.id, role="admin")
    db.add(member)

    return org


@router.get("/{org_id}", response_model=OrgResponse)
async def get_organization(
    org_id: str,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await db.execute(select(Organization).where(Organization.id == org_id))
    org = result.scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return org


@router.get("/{org_id}/metrics")
async def org_metrics(
    org_id: str,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    org_result = await db.execute(select(Organization).where(Organization.id == org_id))
    org = org_result.scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    teams_result = await db.execute(select(Team).where(Team.organization_id == org_id))
    teams = teams_result.scalars().all()

    member_count = 0
    for team in teams:
        count = await db.execute(
            select(func.count(TeamMember.user_id)).where(TeamMember.team_id == team.id)
        )
        member_count += count.scalar() or 0

    return {
        "organization_id": org_id,
        "name": org.name,
        "member_count": member_count,
        "team_count": len(teams),
        "anonymous": True,
        "message": "Team metrics are anonymized for privacy",
    }
