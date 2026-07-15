"""Flexor API Client — Python SDK for Flexor API."""
import httpx
from typing import Any


class FlexorClient:
    def __init__(self, base_url: str = "http://localhost:8000/api/v1", api_key: str | None = None):
        self.base_url = base_url
        self.api_key = api_key
        self._client = httpx.AsyncClient(base_url=base_url, headers=self._headers())

    def _headers(self) -> dict:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    async def get_challenges(self, category: str | None = None, difficulty: str | None = None) -> list[dict]:
        params = {}
        if category:
            params["category"] = category
        if difficulty:
            params["difficulty"] = difficulty
        resp = await self._client.get("/challenges", params=params)
        resp.raise_for_status()
        return resp.json()

    async def start_challenge(self, challenge_id: str) -> dict:
        resp = await self._client.post(f"/challenges/{challenge_id}/start")
        resp.raise_for_status()
        return resp.json()

    async def submit_attempt(self, attempt_id: str, answer: str) -> dict:
        resp = await self._client.post(f"/challenges/attempts/{attempt_id}/submit", json={"answer": answer})
        resp.raise_for_status()
        return resp.json()

    async def get_profile(self) -> dict:
        resp = await self._client.get("/intelligence/profile")
        resp.raise_for_status()
        return resp.json()

    async def get_fitness(self, period: str = "all_time") -> dict:
        resp = await self._client.get(f"/intelligence/fitness?period={period}")
        resp.raise_for_status()
        return resp.json()

    async def get_predictions(self) -> dict:
        resp = await self._client.get("/intelligence/predictions")
        resp.raise_for_status()
        return resp.json()

    async def send_coach_message(self, message: str) -> dict:
        resp = await self._client.post("/coach/message", json={"message": message})
        resp.raise_for_status()
        return resp.json()

    async def ingest_telemetry(self, event_type: str, source: str, metadata: dict | None = None) -> dict:
        resp = await self._client.post("/telemetry/events", json={"event_type": event_type, "source": source, "metadata": metadata})
        resp.raise_for_status()
        return resp.json()

    async def close(self):
        await self._client.aclose()
