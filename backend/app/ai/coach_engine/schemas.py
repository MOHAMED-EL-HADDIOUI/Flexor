from pydantic import BaseModel


class CoachResponse(BaseModel):
    response: str
    hints: list[str]
    follow_up_questions: list[str]


class ConversationResponse(BaseModel):
    id: str
    title: str
    created_at: str
    updated_at: str


class ConversationMessageResponse(BaseModel):
    role: str
    content: str
