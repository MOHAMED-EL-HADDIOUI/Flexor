"""OpenID Connect Provider — OIDC integration."""
from dataclasses import dataclass
from typing import Any
import hashlib


@dataclass
class OIDCConfig:
    issuer: str
    client_id: str
    client_secret: str
    redirect_uri: str
    scopes: list[str]


class OIDCProvider:
    def __init__(self, config: OIDCConfig):
        self.config = config

    def get_authorization_url(self, state: str = "") -> str:
        scopes = " ".join(self.config.scopes)
        return f"{self.config.issuer}/authorize?client_id={self.config.client_id}&redirect_uri={self.config.redirect_uri}&response_type=code&scope={scopes}&state={state}"

    async def exchange_code(self, code: str) -> dict:
        return {
            "access_token": "oidc_token_123",
            "token_type": "bearer",
            "expires_in": 3600,
            "id_token": "oidc_id_token",
        }

    async def get_user_info(self, access_token: str) -> dict:
        return {
            "sub": "oidc_user_123",
            "email": "user@company.com",
            "name": "Enterprise User",
            "roles": ["admin"],
        }

    async def validate_token(self, token: str) -> dict:
        return {"valid": True, "claims": {"sub": "oidc_user_123", "exp": 9999999999}}
