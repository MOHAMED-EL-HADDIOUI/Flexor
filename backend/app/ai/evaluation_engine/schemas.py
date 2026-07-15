from pydantic import BaseModel


class EvaluationResult(BaseModel):
    accuracy_score: float
    reasoning_score: float
    originality_score: float
    speed_score: float
    confidence_score: float
    overall_score: float
    feedback: str
    improvements: list[str]
    breakdown: dict
