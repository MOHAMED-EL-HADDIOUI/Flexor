"""Tenant Manager — Multi-tenant architecture and isolation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Tenant:
    id: str
    name: str
    tier: str = "free"
    settings: dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class TenantManager:
    def __init__(self):
        self._tenants: dict[str, Tenant] = {}

    def create_tenant(self, tenant_id: str, name: str, tier: str = "free") -> Tenant:
        tenant = Tenant(id=tenant_id, name=name, tier=tier)
        self._tenants[tenant_id] = tenant
        return tenant

    def get_tenant(self, tenant_id: str) -> Tenant | None:
        return self._tenants.get(tenant_id)

    def update_settings(self, tenant_id: str, settings: dict):
        tenant = self._tenants.get(tenant_id)
        if tenant:
            tenant.settings.update(settings)

    def get_tier_limits(self, tier: str) -> dict:
        limits = {
            "free": {"users": 5, "challenges": 50, "ai_calls": 100},
            "pro": {"users": 50, "challenges": 500, "ai_calls": 1000},
            "enterprise": {"users": -1, "challenges": -1, "ai_calls": -1},
        }
        return limits.get(tier, limits["free"])

    def check_limits(self, tenant_id: str, metric: str, current_value: int) -> bool:
        tenant = self._tenants.get(tenant_id)
        if not tenant:
            return False
        limits = self.get_tier_limits(tenant.tier)
        limit = limits.get(metric, 0)
        if limit == -1:
            return True
        return current_value < limit

    def list_tenants(self) -> list[dict]:
        return [{"id": t.id, "name": t.name, "tier": t.tier} for t in self._tenants.values()]
