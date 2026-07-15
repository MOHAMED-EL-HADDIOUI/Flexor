"""Rate Limiter — Per-user and per-organization rate limiting."""
import time
from collections import defaultdict
from threading import Lock
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware


class RateLimiter:
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._requests = defaultdict(list)
        self._lock = Lock()

    def is_allowed(self, key: str) -> bool:
        now = time.time()
        with self._lock:
            self._requests[key] = [t for t in self._requests[key] if now - t < self.window_seconds]
            if len(self._requests[key]) >= self.max_requests:
                return False
            self._requests[key].append(now)
            return True

    def get_remaining(self, key: str) -> int:
        now = time.time()
        with self._lock:
            self._requests[key] = [t for t in self._requests[key] if now - t < self.window_seconds]
            return max(0, self.max_requests - len(self._requests[key]))


rate_limiter = RateLimiter()


class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host if request.client else "unknown"
        if not rate_limiter.is_allowed(f"ip:{client_ip}"):
            raise HTTPException(status_code=429, detail="Rate limit exceeded")
        response = await call_next(request)
        remaining = rate_limiter.get_remaining(f"ip:{client_ip}")
        response.headers["X-RateLimit-Remaining"] = str(remaining)
        return response
