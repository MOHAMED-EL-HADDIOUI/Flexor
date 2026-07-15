from pydantic import BaseModel


class MemoryResponse(BaseModel):
    category: str
    key: str
    value: str
    confidence: float
