"""Intent Understanding Engine — Detect user intention, hidden objectives, emotional context."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Intent:
    primary: str
    confidence: float
    secondary: list[str]
    emotional_context: str = "neutral"
    hidden_objectives: list[str] = field(default_factory=list)


class IntentUnderstandingEngine:
    def __init__(self):
        self._intents: list[dict] = []

    async def understand_intent(self, user_input: str, context: dict) -> dict:
        text_lower = user_input.lower()

        primary = "information_seeking"
        confidence = 0.7
        secondary = []

        if any(w in text_lower for w in ["help", "stuck", "confused"]):
            primary = "help_request"
            confidence = 0.85
        elif any(w in text_lower for w in ["create", "build", "make"]):
            primary = "creation"
            confidence = 0.8
        elif any(w in text_lower for w in ["analyze", "explain", "why"]):
            primary = "analysis"
            confidence = 0.75
        elif any(w in text_lower for w in ["improve", "optimize", "better"]):
            primary = "improvement"
            confidence = 0.8
            secondary.append("optimization")

        emotional = "neutral"
        if any(w in text_lower for w in ["frustrated", "angry", "annoyed"]):
            emotional = "negative"
        elif any(w in text_lower for w in ["happy", "great", "awesome"]):
            emotional = "positive"
        elif any(w in text_lower for w in ["worried", "concerned", "anxious"]):
            emotional = "anxious"

        intent = {
            "primary": primary,
            "confidence": confidence,
            "secondary": secondary,
            "emotional_context": emotional,
            "hidden_objectives": [],
        }
        self._intents.append(intent)

        return intent

    def get_intents(self, limit: int = 20) -> list[dict]:
        return self._intents[-limit:]
