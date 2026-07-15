"""Consent Manager — Granular privacy consent management."""
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class ConsentSetting:
    category: str
    enabled: bool
    updated_at: datetime


class ConsentManager:
    DEFAULT_CONSENTS = {
        "telemetry_collection": False,
        "ai_analysis": True,
        "research_participation": False,
        "cross_source_correlation": False,
        "browser_tracking": False,
        "ide_tracking": False,
        "desktop_tracking": False,
    }

    def __init__(self):
        self._consents: dict[str, dict[str, ConsentSetting]] = {}

    def get_consents(self, user_id: str) -> dict[str, bool]:
        user_consents = self._consents.get(user_id, {})
        result = {}
        for category, default in self.DEFAULT_CONSENTS.items():
            if category in user_consents:
                result[category] = user_consents[category].enabled
            else:
                result[category] = default
        return result

    def update_consent(self, user_id: str, category: str, enabled: bool) -> ConsentSetting:
        if user_id not in self._consents:
            self._consents[user_id] = {}
        setting = ConsentSetting(category=category, enabled=enabled, updated_at=datetime.now(timezone.utc))
        self._consents[user_id][category] = setting
        return setting

    def has_consent(self, user_id: str, category: str) -> bool:
        consents = self.get_consents(user_id)
        return consents.get(category, self.DEFAULT_CONSENTS.get(category, False))

    def get_audit_log(self, user_id: str) -> list[dict]:
        user_consents = self._consents.get(user_id, {})
        return [{"category": c.category, "enabled": c.enabled, "updated_at": c.updated_at.isoformat()} for c in user_consents.values()]
