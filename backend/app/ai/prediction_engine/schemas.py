from pydantic import BaseModel


class ScorePrediction(BaseModel):
    predicted_score: float
    confidence: float
    trend: str
    explanation: str
    factors: dict


class RiskPrediction(BaseModel):
    risk: float
    explanation: str
    factors: dict


class SkillGrowthPrediction(BaseModel):
    current_score: float
    predicted_30_days: float
    growth_rate: float
    milestones: dict
    explanation: str
