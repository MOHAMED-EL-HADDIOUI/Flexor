"""Developer API Manager — API keys, OAuth apps, SDK auth."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import secrets


@dataclass
class APIKey:
    id: str
    name: str
    key_hash: str
    prefix: str
    scopes: list[str]
    rate_limit: int = 100
    is_active: bool = True
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class OAuthApp:
    id: str
    name: str
    client_id: str
    redirect_uris: list[str]
    scopes: list[str]
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DeveloperAPIManager:
    def __init__(self):
        self._api_keys: dict[str, APIKey] = {}
        self._oauth_apps: dict[str, OAuthApp] = {}
        self._usage: dict[str, list[dict]] = {}
        self._counter = 0

    def create_api_key(self, name: str, scopes: list[str] | None = None, rate_limit: int = 100) -> dict:
        self._counter += 1
        raw_key = f"fx_{secrets.token_urlsafe(32)}"
        prefix = raw_key[:8]
        key_hash = hashlib.sha256(raw_key.encode()).hexdigest()
        api_key = APIKey(id=f"key_{self._counter}", name=name, key_hash=key_hash, prefix=prefix, scopes=scopes or ["read"], rate_limit=rate_limit)
        self._api_keys[api_key.id] = api_key
        return {"key_id": api_key.id, "key": raw_key, "prefix": prefix, "name": name}

    def validate_key(self, key_hash: str) -> dict:
        for api_key in self._api_keys.values():
            if api_key.key_hash == key_hash and api_key.is_active:
                return {"valid": True, "key_id": api_key.id, "scopes": api_key.scopes, "rate_limit": api_key.rate_limit}
        return {"valid": False}

    def revoke_key(self, key_id: str) -> dict:
        api_key = self._api_keys.get(key_id)
        if not api_key:
            return {"error": "Key not found"}
        api_key.is_active = False
        return {"key_id": key_id, "revoked": True}

    def create_oauth_app(self, name: str, redirect_uris: list[str], scopes: list[str]) -> dict:
        self._counter += 1
        app = OAuthApp(id=f"app_{self._counter}", name=name, client_id=secrets.token_urlsafe(16), redirect_uris=redirect_uris, scopes=scopes)
        self._oauth_apps[app.id] = app
        return {"app_id": app.id, "client_id": app.client_id, "name": name}

    def list_api_keys(self) -> list[dict]:
        return [{"id": k.id, "name": k.name, "prefix": k.prefix, "scopes": k.scopes, "active": k.is_active} for k in self._api_keys.values()]

    def list_oauth_apps(self) -> list[dict]:
        return [{"id": a.id, "name": a.name, "client_id": a.client_id, "status": a.status} for a in self._oauth_apps.values()]

    def record_usage(self, key_id: str, endpoint: str, latency_ms: float):
        if key_id not in self._usage:
            self._usage[key_id] = []
        self._usage[key_id].append({"endpoint": endpoint, "latency_ms": latency_ms, "timestamp": datetime.now(timezone.utc).isoformat()})

    def get_usage(self, key_id: str) -> dict:
        usage = self._usage.get(key_id, [])
        return {"total_requests": len(usage), "endpoints": list(set(u["endpoint"] for u in usage))}


import hashlib
