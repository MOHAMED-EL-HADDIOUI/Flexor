"""Redis Cache Layer — Caching with TTL and invalidation."""
import json
import hashlib
import logging
from functools import wraps
from typing import Any, Callable
import redis.asyncio as redis
from app.core.config import get_settings

logger = logging.getLogger(__name__)

_redis_client: redis.Redis | None = None


async def get_redis() -> redis.Redis:
    global _redis_client
    if _redis_client is None:
        settings = get_settings()
        _redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)
    return _redis_client


async def cache_get(key: str) -> Any | None:
    r = await get_redis()
    data = await r.get(key)
    if data:
        return json.loads(data)
    return None


async def cache_set(key: str, value: Any, ttl: int = 300):
    r = await get_redis()
    await r.set(key, json.dumps(value, default=str), ex=ttl)


async def cache_delete(pattern: str):
    r = await get_redis()
    keys = []
    async for key in r.scan_iter(match=pattern):
        keys.append(key)
    if keys:
        await r.delete(*keys)


def make_cache_key(prefix: str, **kwargs) -> str:
    data = json.dumps(kwargs, sort_keys=True, default=str)
    hash_val = hashlib.md5(data.encode()).hexdigest()[:12]
    return f"flexor:{prefix}:{hash_val}"


def cached(ttl: int = 300, prefix: str = "default"):
    """Decorator for caching route responses."""
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Build cache key from function args (excluding db/session)
            cache_kwargs = {k: v for k, v in kwargs.items() if k not in ("db", "user", "request")}
            key = make_cache_key(prefix, func=func.__name__, **cache_kwargs)

            # Try cache
            result = await cache_get(key)
            if result is not None:
                logger.debug(f"Cache hit: {key}")
                return result

            # Execute function
            result = await func(*args, **kwargs)

            # Store in cache
            if result is not None:
                await cache_set(key, result, ttl)
                logger.debug(f"Cache set: {key}")

            return result
        return wrapper
    return decorator
