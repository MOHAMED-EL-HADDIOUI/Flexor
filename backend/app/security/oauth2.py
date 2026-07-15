"""OAuth2 Provider — OAuth2/OIDC integration."""
from dataclasses import dataclass
from typing import Any


@dataclass
class OAuthToken:
    access_token: str
    token_type: str
    expires_in: int
    refresh_token: str | None = None
    scope: str = ""


class OAuth2Provider:
    def __init__(self, client_id: str, client_secret: str, redirect_uri: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self.redirect_uri = redirect_uri

    def get_authorization_url(self, provider: str, state: str = "") -> str:
        urls = {
            "google": f"https://accounts.google.com/o/oauth2/v2/auth?client_id={self.client_id}&redirect_uri={self.redirect_uri}&response_type=code&scope=openid%20email%20profile&state={state}",
            "github": f"https://github.com/login/oauth/authorize?client_id={self.client_id}&redirect_uri={self.redirect_uri}&scope=user:email&state={state}",
            "microsoft": f"https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id={self.client_id}&redirect_uri={self.redirect_uri}&response_type=code&scope=openid%20email%20profile&state={state}",
        }
        return urls.get(provider, "")

    async def exchange_code(self, provider: str, code: str) -> dict:
        return {"access_token": "mock_token", "token_type": "bearer", "expires_in": 3600}

    async def get_user_info(self, provider: str, access_token: str) -> dict:
        return {"id": "user_123", "email": "user@example.com", "name": "User", "provider": provider}
