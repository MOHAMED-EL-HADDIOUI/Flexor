import enum
from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import String, Float, Integer, Enum, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class AchievementType(str, enum.Enum):
    streak_7 = "streak_7"
    streak_30 = "streak_30"
    bug_fix_30 = "bug_fix_30"
    writer_level_5 = "writer_level_5"
    critical_thinker = "critical_thinker"
    deep_focus = "deep_focus"
    no_ai_friday = "no_ai_friday"
    first_challenge = "first_challenge"
    speed_demon = "speed_demon"
    perfectionist = "perfectionist"


class LeaderboardPeriod(str, enum.Enum):
    daily = "daily"
    weekly = "weekly"
    monthly = "monthly"
    all_time = "all_time"


class UserAchievement(Base):
    __tablename__ = "user_achievements"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: uuid4().hex)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id", ondelete="CASCADE"))
    achievement_type: Mapped[AchievementType] = mapped_column(Enum(AchievementType))
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(500))
    icon_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    unlocked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    user: Mapped["User"] = relationship(back_populates="achievements")


class LeaderboardEntry(Base):
    __tablename__ = "leaderboard_entries"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: uuid4().hex)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id", ondelete="CASCADE"))
    period: Mapped[LeaderboardPeriod] = mapped_column(Enum(LeaderboardPeriod))
    period_start: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    score: Mapped[float] = mapped_column(Float, default=0.0)
    rank: Mapped[int | None] = mapped_column(Integer, nullable=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
