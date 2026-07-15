from pydantic import BaseModel


class LearningPathResponse(BaseModel):
    id: str
    title: str
    description: str
    target_dimension: str
    objectives: list[str]
    milestones: list[dict]
    recommended_frequency: int
    estimated_completion_days: int
    progress_percent: float


class RecommendedPath(BaseModel):
    template_key: str
    title: str
    description: str
    target_dimension: str
    current_score: float
    improvement_potential: float
    objectives: list[str]
    estimated_days: int
