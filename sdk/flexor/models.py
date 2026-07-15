"""SDK Data Models."""
from dataclasses import dataclass
from typing import Any


@dataclass
class Challenge:
    id: str
    title: str
    category: str
    difficulty: str
    prompt: str


@dataclass
class UserProfile:
    overall_score: float
    dimensions: dict[str, float]
    learning_velocity: float
    trend: str


@dataclass
class TelemetryEvent:
    event_type: str
    source: str
    duration_seconds: int | None = None
    metadata: dict | None = None
