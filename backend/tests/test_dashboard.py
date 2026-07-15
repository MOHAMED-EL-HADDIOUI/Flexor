import pytest
from httpx import AsyncClient


async def get_token(client: AsyncClient) -> str:
    reg = await client.post("/api/v1/auth/register", json={
        "email": "dash@example.com",
        "name": "Dashboard User",
        "password": "password123",
    })
    return reg.json()["access_token"]


@pytest.mark.asyncio
async def test_dashboard_overview(client: AsyncClient):
    token = await get_token(client)
    response = await client.get("/api/v1/dashboard/overview", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert "cognitive_score" in data
    assert "level" in data
    assert "streak_days" in data


@pytest.mark.asyncio
async def test_dashboard_radar(client: AsyncClient):
    token = await get_token(client)
    response = await client.get("/api/v1/dashboard/radar", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert "logic" in data
    assert "writing" in data


@pytest.mark.asyncio
async def test_dashboard_trends(client: AsyncClient):
    token = await get_token(client)
    response = await client.get("/api/v1/dashboard/trends", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert "weekly" in data
    assert "monthly" in data


@pytest.mark.asyncio
async def test_dashboard_heatmap(client: AsyncClient):
    token = await get_token(client)
    response = await client.get("/api/v1/dashboard/heatmap", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert "total_active_days" in data
