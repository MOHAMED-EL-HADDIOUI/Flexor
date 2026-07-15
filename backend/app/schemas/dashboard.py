from pydantic import BaseModel


class DashboardOverview(BaseModel):
    cognitive_score: float
    level: str
    xp: int
    streak_days: int
    ai_dependence_score: float
    ai_dependence_label: str
    today_score: float
    weekly_score: float
    challenges_completed_today: int
    challenges_completed_week: int
    independent_wins: int


class RadarData(BaseModel):
    logic: float
    writing: float
    coding: float
    memory: float
    decision_making: float
    communication: float


class TrendPoint(BaseModel):
    date: str
    score: float
    challenges: int


class TrendsResponse(BaseModel):
    weekly: list[TrendPoint]
    monthly: list[TrendPoint]


class HeatmapDay(BaseModel):
    date: str
    count: int
    level: int


class HeatmapResponse(BaseModel):
    data: list[HeatmapDay]
    total_active_days: int
    current_streak: int
    longest_streak: int
