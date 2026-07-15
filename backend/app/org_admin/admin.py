"""Organization Admin — Settings, billing, licenses, security, usage analytics."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class OrganizationSettings:
    org_id: str
    settings: dict[str, Any] = field(default_factory=dict)
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class OrganizationAdmin:
    def __init__(self):
        self._settings: dict[str, OrganizationSettings] = {}
        self._audit_log: list[dict] = []
        self._usage: dict[str, dict] = {}

    async def update_settings(self, org_id: str, settings: dict) -> dict:
        if org_id not in self._settings:
            self._settings[org_id] = OrganizationSettings(org_id=org_id)
        self._settings[org_id].settings.update(settings)
        self._settings[org_id].updated_at = datetime.now(timezone.utc)
        self._audit_log.append({"action": "settings_updated", "org_id": org_id, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"org_id": org_id, "updated": True}

    def get_settings(self, org_id: str) -> dict:
        settings = self._settings.get(org_id)
        return settings.settings if settings else {}

    async def get_billing_overview(self, org_id: str) -> dict:
        usage = self._usage.get(org_id, {"users": 0, "storage_gb": 0, "ai_calls": 0})
        return {"org_id": org_id, "plan": "enterprise", "users": usage["users"], "storage_gb": usage["storage_gb"], "ai_calls": usage["ai_calls"]}

    async def get_usage_analytics(self, org_id: str) -> dict:
        return self._usage.get(org_id, {"users": 0, "active_users": 0, "challenges_completed": 0, "ai_calls": 0})

    def get_audit_log(self, org_id: str | None = None, limit: int = 20) -> list[dict]:
        log = self._audit_log
        if org_id:
            log = [e for e in log if e.get("org_id") == org_id]
        return log[-limit:]

    async def get_security_dashboard(self, org_id: str) -> dict:
        return {
            "org_id": org_id,
            "mfa_enabled": True,
            "sso_configured": False,
            "audit_log_entries": len([e for e in self._audit_log if e.get("org_id") == org_id]),
            "last_security_review": datetime.now(timezone.utc).isoformat(),
        }
