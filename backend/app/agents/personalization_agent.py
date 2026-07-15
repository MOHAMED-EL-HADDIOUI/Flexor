"""Personalization Agent — Optimizes user experience."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class PersonalizationAction:
    user_id: str
    action_type: str
    parameters: dict
    result: dict = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class PersonalizationAgent:
    def __init__(self):
        self.agent_id = "personalization"
        self.user_profiles: dict[str, dict] = {}
        self.actions: list[PersonalizationAction] = []
        self.metrics = {"optimizations": 0, "adaptations": 0}

    async def optimize_experience(self, user_id: str, context: dict) -> dict:
        profile = self.user_profiles.get(user_id, {})
        optimization = {
            "user_id": user_id,
            "difficulty_adjustment": self._calculate_difficulty(profile, context),
            "content_preference": self._detect_preference(profile),
            "learning_cadence": self._detect_cadence(profile),
            "coaching_style": self._detect_coaching_style(profile),
        }

        self.user_profiles[user_id] = {**profile, **optimization}
        self.actions.append(PersonalizationAction(user_id=user_id, action_type="optimize", parameters=optimization))
        self.metrics["optimizations"] += 1
        return optimization

    async def adapt(self, user_id: str, feedback: dict) -> dict:
        profile = self.user_profiles.get(user_id, {})
        adaptation = {
            "user_id": user_id,
            "adjusted_difficulty": feedback.get("suggested_difficulty", profile.get("difficulty_adjustment", "medium")),
            "adjusted_pace": feedback.get("suggested_pace", "normal"),
        }

        self.user_profiles[user_id] = {**profile, **adaptation}
        self.actions.append(PersonalizationAction(user_id=user_id, action_type="adapt", parameters=adaptation))
        self.metrics["adaptations"] += 1
        return adaptation

    def _calculate_difficulty(self, profile: dict, context: dict) -> str:
        score = context.get("overall_score", 50)
        if score < 30: return "easy"
        elif score < 60: return "medium"
        elif score < 85: return "hard"
        else: return "expert"

    def _detect_preference(self, profile: dict) -> str:
        return profile.get("content_preference", "mixed")

    def _detect_cadence(self, profile: dict) -> str:
        return profile.get("learning_cadence", "daily")

    def _detect_coaching_style(self, profile: dict) -> str:
        return profile.get("coaching_style", "socratic")

    def get_profile(self, user_id: str) -> dict:
        return self.user_profiles.get(user_id, {})

    def get_metrics(self) -> dict:
        return self.metrics
