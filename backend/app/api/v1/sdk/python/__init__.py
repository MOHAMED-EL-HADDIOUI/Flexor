"""Python SDK — Auto-generated Flexor Python client."""
import httpx
from typing import Any


class FlexorClient:
    """Flexor Python SDK Client."""

    def __init__(self, base_url: str = "http://localhost:8000/api/v1", api_key: str | None = None):
        self.base_url = base_url
        self.api_key = api_key
        self._client = httpx.AsyncClient(base_url=base_url, headers=self._headers())

    def _headers(self) -> dict:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    async def auth_login(self, email: str, password: str) -> dict:
        resp = await self._client.post("/auth/login", json={"email": email, "password": password})
        resp.raise_for_status()
        return resp.json()

    async def auth_register(self, email: str, name: str, password: str) -> dict:
        resp = await self._client.post("/auth/register", json={"email": email, "name": name, "password": password})
        resp.raise_for_status()
        return resp.json()

    async def auth_me(self) -> dict:
        resp = await self._client.get("/auth/me")
        resp.raise_for_status()
        return resp.json()

    async def list_challenges(self, category: str | None = None, difficulty: str | None = None) -> list[dict]:
        params = {}
        if category: params["category"] = category
        if difficulty: params["difficulty"] = difficulty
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

    async def health(self) -> dict:
        resp = await self._client.get("/health")
        resp.raise_for_status()
        return resp.json()

    async def close(self):
        await self._client.aclose()
