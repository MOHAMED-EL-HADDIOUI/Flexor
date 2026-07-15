"""Base Provider — Abstract base for all AI providers."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import AsyncIterator


@dataclass
class ChatMessage:
    role: str  # system, user, assistant
    content: str


@dataclass
class ChatResponse:
    content: str
    model: str
    usage: dict  # prompt_tokens, completion_tokens, total_tokens
    latency_ms: float
    finish_reason: str = "stop"


class BaseProvider(ABC):
    def __init__(self, api_key: str, model: str, base_url: str | None = None):
        self.api_key = api_key
        self.model = model
        self.base_url = base_url

    @abstractmethod
    async def chat(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024) -> ChatResponse:
        pass

    @abstractmethod
    async def chat_stream(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024) -> AsyncIterator[str]:
        pass

    @abstractmethod
    async def embedding(self, texts: list[str]) -> list[list[float]]:
        pass

    def count_tokens(self, text: str) -> int:
        return len(text) // 4
