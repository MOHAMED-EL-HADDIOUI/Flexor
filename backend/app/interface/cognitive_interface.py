"""Cognitive Interface — Multi-modal interaction layer."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Interaction:
    id: str
    modality: str  # text, voice, visual, contextual
    input_data: dict
    response: dict
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CognitiveInterface:
    def __init__(self):
        self._interactions: list[Interaction] = []
        self._user_preferences: dict[str, dict] = {}
        self._counter = 0

    async def process_input(self, user_id: str, modality: str, input_data: dict) -> dict:
        self._counter += 1

        if modality == "text":
            response = await self._process_text(input_data)
        elif modality == "voice":
            response = await self._process_voice(input_data)
        elif modality == "visual":
            response = await self._process_visual(input_data)
        else:
            response = await self._process_contextual(input_data, user_id)

        interaction = Interaction(
            id=f"int_{self._counter}",
            modality=modality,
            input_data=input_data,
            response=response,
        )
        self._interactions.append(interaction)

        if user_id not in self._user_preferences:
            self._user_preferences[user_id] = {"preferred_modality": modality}
        self._user_preferences[user_id]["last_modality"] = modality

        return {"interaction_id": interaction.id, "response": response, "modality": modality}

    async def _process_text(self, input_data: dict) -> dict:
        text = input_data.get("text", "")
        return {"type": "text", "understanding": f"Processed text: {text[:100]}", "confidence": 0.8}

    async def _process_voice(self, input_data: dict) -> dict:
        return {"type": "voice", "transcription": input_data.get("audio_metadata", {}).get("transcription", ""), "confidence": 0.7}

    async def _process_visual(self, input_data: dict) -> dict:
        return {"type": "visual", "analysis": "Visual content analyzed", "confidence": 0.75}

    async def _process_contextual(self, input_data: dict, user_id: str) -> dict:
        prefs = self._user_preferences.get(user_id, {})
        return {"type": "contextual", "context": input_data, "user_prefs": prefs, "confidence": 0.85}

    def get_user_preferences(self, user_id: str) -> dict:
        return self._user_preferences.get(user_id, {})

    def get_interactions(self, limit: int = 20) -> list[dict]:
        return [{"id": i.id, "modality": i.modality, "timestamp": i.timestamp.isoformat()} for i in self._interactions[-limit:]]
