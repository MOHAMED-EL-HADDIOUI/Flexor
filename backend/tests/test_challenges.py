import pytest
from httpx import AsyncClient


async def get_token(client: AsyncClient) -> str:
    reg = await client.post("/api/v1/auth/register", json={
        "email": "challenge@example.com",
        "name": "Challenge User",
        "password": "password123",
    })
    return reg.json()["access_token"]


@pytest.mark.asyncio
async def test_list_challenges(client: AsyncClient):
    token = await get_token(client)
    response = await client.get("/api/v1/challenges", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_daily_challenges(client: AsyncClient):
    token = await get_token(client)
    response = await client.get("/api/v1/challenges/daily", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_unauthorized_access(client: AsyncClient):
    response = await client.get("/api/v1/challenges")
    assert response.status_code == 403
