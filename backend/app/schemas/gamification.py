from datetime import datetime
from pydantic import BaseModel


class AchievementResponse(BaseModel):
    id: str
    achievement_type: str
    title: str
    description: str
    icon_url: str | None
    unlocked_at: datetime

    model_config = {"from_attributes": True}


class AchievementDefinition(BaseModel):
    type: str
    title: str
    description: str
    icon: str
    requirement: str


class LeaderboardEntry(BaseModel):
    rank: int
    user_id: str
    user_name: str
    user_avatar: str | None
    score: float
    level: str


class LeaderboardResponse(BaseModel):
    period: str
    entries: list[LeaderboardEntry]
    user_rank: int | None


class NotificationResponse(BaseModel):
    id: str
    type: str
    title: str
    body: str
    read: bool
    created_at: datetime

    model_config = {"from_attributes": True}
