from pydantic import BaseModel


class DimensionScore(BaseModel):
    score: float
    confidence_interval: float
    trend: str
    improvement_rate: float
    sessions_count: int
    last_practiced_at: str | None = None


class CognitiveProfileResponse(BaseModel):
    overall_score: float
    learning_velocity: float
    fatigue_score: float
    engagement_score: float
    dimensions: dict[str, DimensionScore]
    last_analysis_at: str | None = None


class DimensionSummary(BaseModel):
    dimension: str
    score: float
    trend: str
    improvement_rate: float
