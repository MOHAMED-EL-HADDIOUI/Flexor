from pydantic import BaseModel


class DecayAlert(BaseModel):
    type: str
    severity: str
    dimension: str
    message: str
    action: str
    priority: int


class WeeklyReport(BaseModel):
    period: dict
    summary: dict
    highlights: list[str]


class MonthlyReport(BaseModel):
    period: dict
    executive_summary: dict
    predictions: dict
    decay_alerts: list
