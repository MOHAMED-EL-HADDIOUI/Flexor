"""Anthropic Provider — Production Claude integration."""
import time
import httpx
from typing import AsyncIterator
from app.ai.providers.base import BaseProvider, ChatMessage, ChatResponse


class AnthropicProvider(BaseProvider):
    def __init__(self, api_key: str, model: str = "claude-3-haiku-20240307", base_url: str = "https://api.anthropic.com/v1"):
        super().__init__(api_key, model, base_url)

    async def chat(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024) -> ChatResponse:
        start = time.time()
        system_msg = ""
        chat_msgs = []
        for m in messages:
            if m.role == "system":
                system_msg = m.content
            else:
                chat_msgs.append({"role": m.role, "content": m.content})

        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(
                f"{self.base_url}/messages",
                headers={"x-api-key": self.api_key, "anthropic-version": "2023-06-01", "Content-Type": "application/json"},
                json={"model": self.model, "max_tokens": max_tokens, "system": system_msg, "messages": chat_msgs, "temperature": temperature},
            )
            resp.raise_for_status()
            data = resp.json()
            latency = (time.time() - start) * 1000

        content = data["content"][0]["text"]
        usage = data.get("usage", {})
        return ChatResponse(content=content, model=self.model, usage={"prompt_tokens": usage.get("input_tokens", 0), "completion_tokens": usage.get("output_tokens", 0), "total_tokens": usage.get("input_tokens", 0) + usage.get("output_tokens", 0)}, latency_ms=round(latency, 1))

    async def chat_stream(self, messages: list[ChatMessage], temperature: float = 0.7, max_tokens: int = 1024) -> AsyncIterator[str]:
        system_msg = ""
        chat_msgs = []
        for m in messages:
            if m.role == "system":
                system_msg = m.content
            else:
                chat_msgs.append({"role": m.role, "content": m.content})

        async with httpx.AsyncClient(timeout=60) as client:
            async with client.stream(
                "POST",
                f"{self.base_url}/messages",
                headers={"x-api-key": self.api_key, "anthropic-version": "2023-06-01", "Content-Type": "application/json"},
                json={"model": self.model, "max_tokens": max_tokens, "system": system_msg, "messages": chat_msgs, "temperature": temperature, "stream": True},
            ) as response:
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        import json
                        try:
                            data = json.loads(line[6:])
                            if data.get("type") == "content_block_delta":
                                yield data["delta"].get("text", "")
                        except:
                            pass

    async def embedding(self, texts: list[str]) -> list[list[float]]:
        raise NotImplementedError("Anthropic does not provide embedding API")
