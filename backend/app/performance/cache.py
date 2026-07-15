"""Cache Manager — Redis caching with TTL and invalidation."""
import json
import hashlib
from typing import Any, Callable
from functools import wraps
from app.core.cache import get_redis, cache_get, cache_set, cache_delete


class CacheManager:
    def __init__(self):
        self._hit_count = 0
        self._miss_count = 0

    async def get(self, key: str) -> Any | None:
        result = await cache_get(key)
        if result is not None:
            self._hit_count += 1
        else:
            self._miss_count += 1
        return result

    async def set(self, key: str, value: Any, ttl: int = 300):
        await cache_set(key, value, ttl)

    async def delete(self, pattern: str):
        await cache_delete(pattern)

    def get_stats(self) -> dict:
        total = self._hit_count + self._miss_count
        return {
            "hits": self._hit_count,
            "misses": self._miss_count,
            "hit_rate": round(self._hit_count / max(total, 1) * 100, 1),
        }


cache_manager = CacheManager()


def cached(ttl: int = 300, prefix: str = "default"):
    """Decorator for caching route responses."""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            cache_kwargs = {k: v for k, v in kwargs.items() if k not in ("db", "user", "request")}
            key = f"flexor:{prefix}:{func.__name__}:{hashlib.md5(json.dumps(cache_kwargs, sort_keys=True, default=str).encode()).hexdigest()[:12]}"
            result = await cache_manager.get(key)
            if result is not None:
                return result
            result = await func(*args, **kwargs)
            if result is not None:
                await cache_manager.set(key, result, ttl)
            return result
        return wrapper
    return decorator
