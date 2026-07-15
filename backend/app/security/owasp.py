"""OWASP Protection — Security headers and input validation."""
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
import re


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        return response


class InputValidator:
    DANGEROUS_PATTERNS = [
        r"<script", r"javascript:", r"on\w+\s*=", r"union\s+select",
        r"drop\s+table", r"insert\s+into", r"delete\s+from",
    ]

    @staticmethod
    def validate_input(value: str) -> dict:
        for pattern in InputValidator.DANGEROUS_PATTERNS:
            if re.search(pattern, value, re.IGNORECASE):
                return {"valid": False, "reason": f"Potentially dangerous input detected"}
        return {"valid": True}

    @staticmethod
    def sanitize(value: str) -> str:
        value = re.sub(r'<[^>]+>', '', value)
        value = re.sub(r'["\';\\]', '', value)
        return value.strip()
