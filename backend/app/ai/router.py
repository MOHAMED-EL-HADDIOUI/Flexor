"""AI Provider Router — Route requests to appropriate provider with fallback."""
import time
import logging
from app.ai.providers.base import BaseProvider, ChatMessage, ChatResponse
from app.core.config import get_settings

logger = logging.getLogger(__name__)


class AIProviderRouter:
    def __init__(self):
        self._providers: list[BaseProvider] = []
        self._metrics: dict[str, dict] = {}

    def register_provider(self, provider: BaseProvider, priority: int = 0):
        self._providers.append((priority, provider))
        self._providers.sort(key=lambda x: x[0])

    async def chat(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024) -> ChatResponse:
        for priority, provider in self._providers:
            try:
                result = await provider.chat(messages, temperature, max_tokens)
                provider_name = provider.__class__.__name__
                if provider_name not in self._metrics:
                    self._metrics[provider_name] = {"calls": 0, "errors": 0, "total_latency": 0}
                self._metrics[provider_name]["calls"] += 1
                self._metrics[provider_name]["total_latency"] += result.latency_ms
                return result
            except Exception as e:
                provider_name = provider.__class__.__name__
                if provider_name not in self._metrics:
                    self._metrics[provider_name] = {"calls": 0, "errors": 0, "total_latency": 0}
                self._metrics[provider_name]["errors"] += 1
                logger.warning(f"Provider {provider_name} failed: {e}")
                continue

        raise RuntimeError("All AI providers failed")

    async def chat_stream(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024):
        for priority, provider in self._providers:
            try:
                async for chunk in provider.chat_stream(messages, temperature, max_tokens):
                    yield chunk
                return
            except Exception as e:
                logger.warning(f"Provider {provider.__class__.__name__} stream failed: {e}")
                continue
        raise RuntimeError("All AI providers failed for streaming")

    def get_metrics(self) -> dict:
        metrics = {}
        for name, data in self._metrics.items():
            avg_latency = data["total_latency"] / max(data["calls"], 1)
            metrics[name] = {"calls": data["calls"], "errors": data["errors"], "avg_latency_ms": round(avg_latency, 1), "error_rate": round(data["errors"] / max(data["calls"], 1) * 100, 1)}
        return metrics


ai_router = AIProviderRouter()
