from pydantic import BaseModel


class CoachMessage(BaseModel):
    message: str


class CoachResponse(BaseModel):
    response: str
    hints: list[str]
    follow_up_questions: list[str]
