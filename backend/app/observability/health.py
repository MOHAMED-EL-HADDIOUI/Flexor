"""Health Checker — Readiness and liveness probes."""
from sqlalchemy import text
from app.core.database import async_session
from app.core.cache import get_redis


class HealthChecker:
    async def check_database(self) -> dict:
        try:
            async with async_session() as db:
                await db.execute(text("SELECT 1"))
            return {"status": "ok"}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    async def check_redis(self) -> dict:
        try:
            r = await get_redis()
            await r.ping()
            return {"status": "ok"}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    async def check_all(self) -> dict:
        db_status = await self.check_database()
        redis_status = await self.check_redis()
        all_healthy = db_status["status"] == "ok" and redis_status["status"] == "ok"
        return {
            "status": "healthy" if all_healthy else "degraded",
            "checks": {"database": db_status, "redis": redis_status},
        }


health_checker = HealthChecker()
