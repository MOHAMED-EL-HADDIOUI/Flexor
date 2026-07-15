"""LLM Providers — Multi-provider abstraction for AI calls."""
import json
import httpx
from abc import ABC, abstractmethod
from app.core.config import get_settings


class LLMProvider(ABC):
    @abstractmethod
    async def chat(self, messages: list[dict], model: str | None = None, temperature: float = 0.7, max_tokens: int = 1024) -> str:
        pass

    @abstractmethod
    async def chat_json(self, messages: list[dict], model: str | None = None, temperature: float = 0.3, max_tokens: int = 1024) -> dict:
        pass


class NVIDIAProvider(LLMProvider):
    async def chat(self, messages, model=None, temperature=0.7, max_tokens=1024):
        settings = get_settings()
        model = model or settings.NVIDIA_MODEL
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(
                f"{settings.NVIDIA_API_BASE_URL}/chat/completions",
                headers={"Authorization": f"Bearer {settings.NVIDIA_API_KEY}", "Content-Type": "application/json"},
                json={"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens},
            )
            resp.raise_for_status()
            return resp.json()["choices"][0]["message"]["content"]

    async def chat_json(self, messages, model=None, temperature=0.3, max_tokens=1024):
        content = await self.chat(messages, model, temperature, max_tokens)
        content = content.strip()
        if content.startswith("```"):
            content = content.split("\n", 1)[1].rsplit("```", 1)[0]
        return json.loads(content)


class OpenAIProvider(LLMProvider):
    async def chat(self, messages, model=None, temperature=0.7, max_tokens=1024):
        settings = get_settings()
        api_key = getattr(settings, "OPENAI_API_KEY", None)
        if not api_key:
            raise ValueError("OPENAI_API_KEY not configured")
        model = model or "gpt-4o-mini"
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                json={"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens},
            )
            resp.raise_for_status()
            return resp.json()["choices"][0]["message"]["content"]

    async def chat_json(self, messages, model=None, temperature=0.3, max_tokens=1024):
        content = await self.chat(messages, model, temperature, max_tokens)
        content = content.strip()
        if content.startswith("```"):
            content = content.split("\n", 1)[1].rsplit("```", 1)[0]
        return json.loads(content)


class OllamaProvider(LLMProvider):
    async def chat(self, messages, model=None, temperature=0.7, max_tokens=1024):
        settings = get_settings()
        base_url = getattr(settings, "OLLAMA_BASE_URL", "http://localhost:11434")
        model = model or "llama3"
        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(
                f"{base_url}/api/chat",
                json={"model": model, "messages": messages, "stream": False, "options": {"temperature": temperature, "num_predict": max_tokens}},
            )
            resp.raise_for_status()
            return resp.json()["message"]["content"]

    async def chat_json(self, messages, model=None, temperature=0.3, max_tokens=1024):
        content = await self.chat(messages, model, temperature, max_tokens)
        content = content.strip()
        if content.startswith("```"):
            content = content.split("\n", 1)[1].rsplit("```", 1)[0]
        return json.loads(content)


class LocalProvider(LLMProvider):
    """Fallback: returns structured error when no provider is available."""
    async def chat(self, messages, model=None, temperature=0.7, max_tokens=1024):
        raise ValueError("No LLM provider configured. Set LLM_PROVIDER environment variable.")

    async def chat_json(self, messages, model=None, temperature=0.3, max_tokens=1024):
        raise ValueError("No LLM provider configured. Set LLM_PROVIDER environment variable.")
