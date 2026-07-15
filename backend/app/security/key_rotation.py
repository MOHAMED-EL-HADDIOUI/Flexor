"""Key Rotation — Automatic key rotation for security."""
from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
from typing import Any
import secrets


@dataclass
class KeySet:
    name: str
    current_key: str
    previous_key: str | None
    created_at: datetime
    expires_at: datetime
    rotation_days: int = 90


class KeyRotationManager:
    def __init__(self):
        self._keys: dict[str, KeySet] = {}

    def create_key(self, name: str, rotation_days: int = 90) -> str:
        key = secrets.token_hex(32)
        self._keys[name] = KeySet(
            name=name,
            current_key=key,
            previous_key=None,
            created_at=datetime.now(timezone.utc),
            expires_at=datetime.now(timezone.utc) + timedelta(days=rotation_days),
            rotation_days=rotation_days,
        )
        return key

    def rotate_key(self, name: str) -> str:
        key_set = self._keys.get(name)
        if not key_set:
            raise ValueError(f"Key set '{name}' not found")

        new_key = secrets.token_hex(32)
        key_set.previous_key = key_set.current_key
        key_set.current_key = new_key
        key_set.created_at = datetime.now(timezone.utc)
        key_set.expires_at = datetime.now(timezone.utc) + timedelta(days=key_set.rotation_days)
        return new_key

    def needs_rotation(self, name: str) -> bool:
        key_set = self._keys.get(name)
        if not key_set:
            return False
        return datetime.now(timezone.utc) > key_set.expires_at

    def get_key(self, name: str) -> str | None:
        key_set = self._keys.get(name)
        return key_set.current_key if key_set else None

    def list_keys(self) -> list[dict]:
        return [{"name": k.name, "expires_at": k.expires_at.isoformat(), "needs_rotation": self.needs_rotation(k.name)} for k in self._keys.values()]
