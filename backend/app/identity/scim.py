"""SCIM Provider — User provisioning and synchronization."""
from dataclasses import dataclass
from typing import Any
from datetime import datetime, timezone


@dataclass
class SCIMUser:
    id: str
    userName: str
    emails: list[dict]
    name: dict
    active: bool = True


class SCIMProvider:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url
        self.token = token

    async def provision_user(self, user_data: dict) -> dict:
        return {
            "id": f"scim_{user_data.get('userName', 'user')}",
            "userName": user_data.get("userName"),
            "active": True,
            "created": datetime.now(timezone.utc).isoformat(),
        }

    async def update_user(self, user_id: str, user_data: dict) -> dict:
        return {"id": user_id, "updated": datetime.now(timezone.utc).isoformat()}

    async def deprovision_user(self, user_id: str) -> dict:
        return {"id": user_id, "active": False, "deprovisioned_at": datetime.now(timezone.utc).isoformat()}

    async def sync_users(self, users: list[dict]) -> dict:
        provisioned = 0
        for user in users:
            await self.provision_user(user)
            provisioned += 1
        return {"provisioned": provisioned, "total": len(users)}

    def get_schema(self) -> dict:
        return {
            "schemas": ["urn:ietf:params:scim:schemas:core:2.0:User"],
            "name": {"familyName": "string", "givenName": "string"},
            "emails": [{"value": "string", "type": "work", "primary": True}],
            "active": True,
        }
