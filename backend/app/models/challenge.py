import enum
from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import String, Integer, Text, Boolean, Enum, DateTime, ForeignKey, Float, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class ChallengeCategory(str, enum.Enum):
    writing = "writing"
    coding = "coding"
    decision = "decision"
    math = "math"
    memory = "memory"
    communication = "communication"
    critical_thinking = "critical_thinking"
    bug_fixing = "bug_fixing"
    product_design = "product_design"
    system_design = "system_design"
    presentation = "presentation"
    interview = "interview"


class Difficulty(str, enum.Enum):
    easy = "easy"
    medium = "medium"
    hard = "hard"
    expert = "expert"


class AnswerType(str, enum.Enum):
    text = "text"
    code = "code"
    multiple_choice = "multiple_choice"


class AttemptStatus(str, enum.Enum):
    in_progress = "in_progress"
    submitted = "submitted"
    evaluated = "evaluated"


class Challenge(Base):
    __tablename__ = "challenges"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: uuid4().hex)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    category: Mapped[ChallengeCategory] = mapped_column(Enum(ChallengeCategory))
    difficulty: Mapped[Difficulty] = mapped_column(Enum(Difficulty))
    time_limit_seconds: Mapped[int] = mapped_column(Integer, default=300)
    prompt: Mapped[str] = mapped_column(Text)
    expected_answer_type: Mapped[AnswerType] = mapped_column(Enum(AnswerType), default=AnswerType.text)
    sample_solution: Mapped[str | None] = mapped_column(Text, nullable=True)
    evaluation_criteria: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    attempts: Mapped[list["ChallengeAttempt"]] = relationship(back_populates="challenge")


class ChallengeAttempt(Base):
    __tablename__ = "challenge_attempts"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: uuid4().hex)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id", ondelete="CASCADE"))
    challenge_id: Mapped[str] = mapped_column(String(36), ForeignKey("challenges.id"))
    answer: Mapped[str | None] = mapped_column(Text, nullable=True)
    time_taken_seconds: Mapped[int | None] = mapped_column(Integer, nullable=True)
    accuracy_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    originality_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    reasoning_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    speed_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    confidence_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    overall_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    ai_evaluation: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    status: Mapped[AttemptStatus] = mapped_column(Enum(AttemptStatus), default=AttemptStatus.in_progress)
    used_ai_hint: Mapped[bool] = mapped_column(Boolean, default=False)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    submitted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    evaluated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    user: Mapped["User"] = relationship(back_populates="attempts")
    challenge: Mapped["Challenge"] = relationship(back_populates="attempts")
