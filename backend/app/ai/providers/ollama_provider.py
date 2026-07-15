"""Ollama Provider — Local model integration."""
import time
import httpx
from typing import AsyncIterator
from app.ai.providers.base import BaseProvider, ChatMessage, ChatResponse


class OllamaProvider(BaseProvider):
    def __init__(self, api_key: str = "", model: str = "llama3", base_url: str = "http://localhost:11434"):
        super().__init__(api_key, model, base_url)

    async def chat(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024) -> ChatResponse:
        start = time.time()
        async with httpx.AsyncClient(timeout=120) as client:
            resp = await client.post(
                f"{self.base_url}/api/chat",
                json={"model": self.model, "messages": [{"role": m.role, "content": m.content} for m in messages], "stream": False, "options": {"temperature": temperature, "num_predict": max_tokens}},
            )
            resp.raise_for_status()
            data = resp.json()
            latency = (time.time() - start) * 1000

        return ChatResponse(content=data["message"]["content"], model=self.model, usage={"prompt_tokens": data.get("prompt_eval_count", 0), "completion_tokens": data.get("eval_count", 0), "total_tokens": data.get("prompt_eval_count", 0) + data.get("eval_count", 0)}, latency_ms=round(latency, 1))

    async def chat_stream(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024) -> AsyncIterator[str]:
        async with httpx.AsyncClient(timeout=120) as client:
            async with client.stream(
                "POST",
                f"{self.base_url}/api/chat",
                json={"model": self.model, "messages": [{"role": m.role, "content": m.content} for m in messages], "stream": True, "options": {"temperature": temperature, "num_predict": max_tokens}},
            ) as response:
                async for line in response.aiter_lines():
                    if line:
                        import json
                        try:
                            data = json.loads(line)
                            if "message" in data:
                                yield data["message"]["content"]
                        except:
                            pass

    async def embedding(self, texts: list[str]) -> list[list[float]]:
        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(
                f"{self.base_url}/api/embeddings",
                json={"model": self.model, "input": texts},
            )
            resp.raise_for_status()
            data = resp.json()
            return [data["embedding"]]
