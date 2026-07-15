from pydantic import BaseModel


class FitnessScoreResponse(BaseModel):
    overall_score: float
    breakdown: dict[str, float]
    explanation: str
    skill_scores: dict[str, float]
    period: str
    total_challenges: int


class FitnessHistoryPoint(BaseModel):
    date: str
    challenges: int
    avg_score: float
