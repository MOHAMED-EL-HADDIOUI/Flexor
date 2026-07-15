"""Database Connection Pool — Optimized connection management."""
from dataclasses import dataclass
from typing import Any


@dataclass
class PoolConfig:
    min_connections: int = 5
    max_connections: int = 20
    timeout_seconds: int = 30
    retry_attempts: int = 3


class ConnectionPool:
    def __init__(self, config: PoolConfig | None = None):
        self.config = config or PoolConfig()
        self._active = 0
        self._idle = 0
        self._waiting = 0

    async def acquire(self) -> dict:
        if self._active < self.config.max_connections:
            self._active += 1
            return {"status": "acquired", "active": self._active}
        self._waiting += 1
        return {"status": "waiting", "position": self._waiting}

    async def release(self):
        if self._active > 0:
            self._active -= 1

    def get_stats(self) -> dict:
        return {
            "active": self._active,
            "idle": self._idle,
            "waiting": self._waiting,
            "max_connections": self.config.max_connections,
            "utilization": round(self._active / max(self.config.max_connections, 1) * 100, 1),
        }


connection_pool = ConnectionPool()
