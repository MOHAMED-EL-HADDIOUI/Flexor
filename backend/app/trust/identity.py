"""AI Identity Manager — Manage AI identities, permissions, reputation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AIIdentity:
    id: str
    name: str
    identity_type: str  # agent, model, service
    permissions: list[str]
    reputation_score: float = 0.5
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AIIdentityManager:
    def __init__(self):
        self._identities: dict[str, AIIdentity] = {}
        self._counter = 0

    def create_identity(self, name: str, identity_type: str, permissions: list[str]) -> AIIdentity:
        self._counter += 1
        identity = AIIdentity(id=f"ai_{self._counter}", name=name, identity_type=identity_type, permissions=permissions)
        self._identities[identity.id] = identity
        return identity

    def get_identity(self, identity_id: str) -> AIIdentity | None:
        return self._identities.get(identity_id)

    def update_reputation(self, identity_id: str, score: float):
        identity = self._identities.get(identity_id)
        if identity:
            identity.reputation_score = identity.reputation_score * 0.9 + score * 0.1

    def check_permission(self, identity_id: str, permission: str) -> bool:
        identity = self._identities.get(identity_id)
        return permission in identity.permissions if identity else False

    def list_identities(self) -> list[dict]:
        return [{"id": i.id, "name": i.name, "type": i.identity_type, "reputation": round(i.reputation_score, 2)} for i in self._identities.values()]
