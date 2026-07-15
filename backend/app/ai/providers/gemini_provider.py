"""Gemini Provider — Production Google Gemini integration."""
import time
import httpx
from typing import AsyncIterator
from app.ai.providers.base import BaseProvider, ChatMessage, ChatResponse


class GeminiProvider(BaseProvider):
    def __init__(self, api_key: str, model: str = "gemini-1.5-flash", base_url: str = "https://generativelanguage.googleapis.com/v1beta"):
        super().__init__(api_key, model, base_url)

    async def chat(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024) -> ChatResponse:
        start = time.time()
        contents = []
        for m in messages:
            role = "user" if m.role == "user" else "model"
            contents.append({"role": role, "parts": [{"text": m.content}]})

        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(
                f"{self.base_url}/models/{self.model}:generateContent?key={self.api_key}",
                headers={"Content-Type": "application/json"},
                json={"contents": contents, "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens}},
            )
            resp.raise_for_status()
            data = resp.json()
            latency = (time.time() - start) * 1000

        content = data["candidates"][0]["content"]["parts"][0]["text"]
        usage = data.get("usageMetadata", {})
        return ChatResponse(content=content, model=self.model, usage={"prompt_tokens": usage.get("promptTokenCount", 0), "completion_tokens": usage.get("candidatesTokenCount", 0), "total_tokens": usage.get("totalTokenCount", 0)}, latency_ms=round(latency, 1))

    async def chat_stream(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024) -> AsyncIterator[str]:
        contents = [{"role": "user" if m.role == "user" else "model", "parts": [{"text": m.content}]} for m in messages]
        async with httpx.AsyncClient(timeout=60) as client:
            async with client.stream(
                "POST",
                f"{self.base_url}/models/{self.model}:streamGenerateContent?key={self.api_key}",
                headers={"Content-Type": "application/json"},
                json={"contents": contents, "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens}},
            ) as response:
                async for line in response.aiter_lines():
                    if line:
                        import json
                        try:
                            data = json.loads(line)
                            if "candidates" in data:
                                yield data["candidates"][0]["content"]["parts"][0]["text"]
                        except:
                            pass

    async def embedding(self, texts: list[str]) -> list[list[float]]:
        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(
                f"{self.base_url}/models/text-embedding-004:embedContent?key={self.api_key}",
                headers={"Content-Type": "application/json"},
                json={"model": "text-embedding-004", "content": {"parts": [{"text": t} for t in texts]}},
            )
            resp.raise_for_status()
            data = resp.json()
            return [item["embedding"]["values"] for item in data.get("embeddings", [])]
