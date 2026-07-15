from pydantic import BaseModel


class AdaptiveChallenge(BaseModel):
    challenge_id: str
    title: str
    category: str
    difficulty: str
    explanation: str
    reasons: list[str]
