"""Base Plugin Interface — Abstract base for all plugins."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class PluginManifest:
    name: str
    version: str
    description: str
    author: str = "Flexor"
    challenge_categories: list[str] = field(default_factory=list)
    evaluator: str | None = None
    coach_prompt: str | None = None


class Plugin(ABC):
    @abstractmethod
    def get_manifest(self) -> PluginManifest:
        pass

    @abstractmethod
    async def generate_challenge(self, difficulty: str, context: dict) -> dict:
        pass

    @abstractmethod
    async def evaluate_answer(self, answer: str, challenge: dict) -> dict:
        pass

    def get_coach_prompt_addition(self) -> str:
        return ""
