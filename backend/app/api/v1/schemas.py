"""Centralized API Schemas — All Pydantic models for API requests/responses."""
from pydantic import BaseModel, EmailStr, Field
from typing import Any, Optional
from datetime import datetime


# ─── Auth Schemas ──────────────────────────────────────────

class RegisterRequest(BaseModel):
    email: EmailStr
    name: str = Field(..., min_length=1, max_length=255)
    password: str = Field(..., min_length=8)

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class RefreshRequest(BaseModel):
    refresh_token: str

class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    cognitive_score: float
    level: str
    xp: int
    streak_days: int


# ─── Challenge Schemas ─────────────────────────────────────

class ChallengeResponse(BaseModel):
    id: str
    title: str
    description: str
    category: str
    difficulty: str
    time_limit_seconds: int

class AttemptSubmit(BaseModel):
    answer: str = Field(..., min_length=1)

class AttemptResponse(BaseModel):
    id: str
    challenge_id: str
    status: str
    overall_score: float | None = None
    ai_evaluation: dict | None = None


# ─── Dashboard Schemas ─────────────────────────────────────

class DashboardOverview(BaseModel):
    cognitive_score: float
    level: str
    xp: int
    streak_days: int
    today_score: float
    weekly_score: float

class RadarData(BaseModel):
    logic: float
    writing: float
    coding: float
    memory: float
    decision_making: float
    communication: float


# ─── Intelligence Schemas ──────────────────────────────────

class CognitiveProfileResponse(BaseModel):
    overall_score: float
    learning_velocity: float
    dimensions: dict[str, Any]

class FitnessScoreResponse(BaseModel):
    overall_score: float
    breakdown: dict[str, float]
    explanation: str
    period: str

class PredictionResponse(BaseModel):
    predicted_score: float
    confidence: float
    trend: str
    factors: dict[str, Any]

class LearningPathResponse(BaseModel):
    id: str
    title: str
    description: str
    target_dimension: str
    progress_percent: float


# ─── Coach Schemas ─────────────────────────────────────────

class CoachMessage(BaseModel):
    message: str = Field(..., min_length=1)

class CoachResponse(BaseModel):
    response: str
    hints: list[str]
    follow_up_questions: list[str]


# ─── Error Schemas ─────────────────────────────────────────

class ErrorResponse(BaseModel):
    detail: str
    status_code: int
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


# ─── Pagination Schemas ────────────────────────────────────

class PaginatedResponse(BaseModel):
    items: list[Any]
    total: int
    page: int
    page_size: int
    has_next: bool


# ─── Health Schemas ────────────────────────────────────────

class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: str

class ReadinessResponse(BaseModel):
    status: str
    checks: dict[str, str]
