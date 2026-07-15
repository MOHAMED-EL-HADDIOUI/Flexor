"""Cognitive Profile model - tracks user's cognitive dimensions over time."""
import enum
from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import String, Float, Integer, Enum, DateTime, ForeignKey, JSON, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class CognitiveDimension(str, enum.Enum):
    logical_reasoning = "logical_reasoning"
    critical_thinking = "critical_thinking"
    memory = "memory"
    coding = "coding"
    writing = "writing"
    communication = "communication"
    decision_making = "decision_making"
    creativity = "creativity"
    systems_thinking = "systems_thinking"
    learning_speed = "learning_speed"
    focus = "focus"
    consistency = "consistency"
    confidence = "confidence"
    mathematics = "mathematics"


class TrendDirection(str, enum.Enum):
    improving = "improving"
    stable = "stable"
    declining = "declining"


class CognitiveDimensionScore(Base):
    """Individual dimension score within a cognitive profile."""
    __tablename__ = "cognitive_dimension_scores"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: uuid4().hex)
    profile_id: Mapped[str] = mapped_column(String(36), ForeignKey("cognitive_profiles.id", ondelete="CASCADE"))
    dimension: Mapped[CognitiveDimension] = mapped_column(Enum(CognitiveDimension))
    score: Mapped[float] = mapped_column(Float, default=50.0)
    confidence_interval: Mapped[float] = mapped_column(Float, default=20.0)
    trend: Mapped[TrendDirection] = mapped_column(Enum(TrendDirection), default=TrendDirection.stable)
    improvement_rate: Mapped[float] = mapped_column(Float, default=0.0)
    sessions_count: Mapped[int] = mapped_column(Integer, default=0)
    last_practiced_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    profile: Mapped["CognitiveProfile"] = relationship(back_populates="dimensions")


class CognitiveProfile(Base):
    """Main cognitive profile for a user - continuously evolving."""
    __tablename__ = "cognitive_profiles"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: uuid4().hex)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id", ondelete="CASCADE"), unique=True)
    overall_score: Mapped[float] = mapped_column(Float, default=50.0)
    learning_velocity: Mapped[float] = mapped_column(Float, default=1.0)
    fatigue_score: Mapped[float] = mapped_column(Float, default=0.0)
    engagement_score: Mapped[float] = mapped_column(Float, default=50.0)
    streak_resilience: Mapped[float] = mapped_column(Float, default=50.0)
    challenge_preference: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    last_analysis_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    dimensions: Mapped[list["CognitiveDimensionScore"]] = relationship(back_populates="profile", cascade="all, delete-orphan")


class SkillDecay(Base):
    """Tracks skill decay for each dimension."""
    __tablename__ = "skill_decay"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: uuid4().hex)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id", ondelete="CASCADE"))
    dimension: Mapped[CognitiveDimension] = mapped_column(Enum(CognitiveDimension))
    current_score: Mapped[float] = mapped_column(Float)
    predicted_score: Mapped[float] = mapped_column(Float)
    days_since_practice: Mapped[int] = mapped_column(Integer, default=0)
    retention_rate: Mapped[float] = mapped_column(Float, default=1.0)
    decay_rate: Mapped[float] = mapped_column(Float, default=0.05)
    recommended_review_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    priority: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))


class LearningPath(Base):
    """Personalized learning path for a user."""
    __tablename__ = "learning_paths"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: uuid4().hex)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(500))
    target_dimension: Mapped[CognitiveDimension] = mapped_column(Enum(CognitiveDimension))
    objectives: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    milestones: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    recommended_frequency: Mapped[int] = mapped_column(Integer, default=3)
    estimated_completion_days: Mapped[int] = mapped_column(Integer, default=30)
    progress_percent: Mapped[float] = mapped_column(Float, default=0.0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))


class Prediction(Base):
    """Predictive analytics for a user."""
    __tablename__ = "predictions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: uuid4().hex)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id", ondelete="CASCADE"))
    prediction_type: Mapped[str] = mapped_column(String(100))
    predicted_value: Mapped[float] = mapped_column(Float)
    confidence: Mapped[float] = mapped_column(Float)
    explanation: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    factors: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
