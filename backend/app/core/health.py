"""Health Checks — Readiness and liveness probes."""
from fastapi import APIRouter
from sqlalchemy import text
from app.core.database import async_session
from app.core.cache import get_redis
import logging

logger = logging.getLogger(__name__)
router = APIRouter(tags=["health"])


@router.get("/health")
async def health():
    return {"status": "healthy", "version": "2.0.0"}


@router.get("/health/ready")
async def readiness():
    checks = {"database": "ok", "redis": "ok"}
    try:
        async with async_session() as db:
            await db.execute(text("SELECT 1"))
    except Exception as e:
        checks["database"] = f"error: {e}"

    try:
        r = await get_redis()
        await r.ping()
    except Exception as e:
        checks["redis"] = f"error: {e}"

    status = "ready" if all(v == "ok" for v in checks.values()) else "not_ready"
    return {"status": status, "checks": checks}


@router.get("/health/live")
async def liveness():
    return {"status": "alive"}
