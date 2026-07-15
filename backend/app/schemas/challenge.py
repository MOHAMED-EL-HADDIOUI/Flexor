from datetime import datetime
from pydantic import BaseModel


class ChallengeBase(BaseModel):
    title: str
    description: str
    category: str
    difficulty: str
    time_limit_seconds: int = 300
    prompt: str
    expected_answer_type: str = "text"
    sample_solution: str | None = None
    evaluation_criteria: dict | None = None


class ChallengeCreate(ChallengeBase):
    pass


class ChallengeResponse(BaseModel):
    id: str
    title: str
    description: str
    category: str
    difficulty: str
    time_limit_seconds: int
    prompt: str
    expected_answer_type: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class ChallengeDetail(ChallengeResponse):
    sample_solution: str | None
    evaluation_criteria: dict | None


class AttemptCreate(BaseModel):
    pass


class AttemptSubmit(BaseModel):
    answer: str


class AttemptResponse(BaseModel):
    id: str
    challenge_id: str
    status: str
    time_taken_seconds: int | None
    accuracy_score: float | None
    originality_score: float | None
    reasoning_score: float | None
    speed_score: float | None
    confidence_score: float | None
    overall_score: float | None
    used_ai_hint: bool
    started_at: datetime
    submitted_at: datetime | None
    evaluated_at: datetime | None

    model_config = {"from_attributes": True}


class AttemptEvaluation(BaseModel):
    accuracy_score: float
    originality_score: float
    reasoning_score: float
    speed_score: float
    confidence_score: float
    overall_score: float
    feedback: str
    breakdown: dict
