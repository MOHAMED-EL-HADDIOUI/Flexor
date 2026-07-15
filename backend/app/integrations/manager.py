"""Integration Manager — Connect external services."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Integration:
    id: str
    name: str
    service_type: str
    status: str = "connected"
    config: dict = field(default_factory=dict)
    last_sync: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


INTEGRATION_TEMPLATES = {
    "google_workspace": {"name": "Google Workspace", "features": ["calendar", "drive", "gmail"]},
    "microsoft_365": {"name": "Microsoft 365", "features": ["outlook", "onedrive", "teams"]},
    "slack": {"name": "Slack", "features": ["messages", "channels", "notifications"]},
    "discord": {"name": "Discord", "features": ["messages", "channels"]},
    "github": {"name": "GitHub", "features": ["repositories", "issues", "pull_requests"]},
    "gitlab": {"name": "GitLab", "features": ["repositories", "issues", "merge_requests"]},
    "jira": {"name": "Jira", "features": ["issues", "sprints", "boards"]},
    "linear": {"name": "Linear", "features": ["issues", "projects", "cycles"]},
    "notion": {"name": "Notion", "features": ["pages", "databases", "wikis"]},
    "trello": {"name": "Trello", "features": ["boards", "cards", "lists"]},
}


class IntegrationManager:
    def __init__(self):
        self._integrations: dict[str, Integration] = {}
        self._counter = 0

    async def connect(self, service_type: str, config: dict) -> dict:
        template = INTEGRATION_TEMPLATES.get(service_type, {"name": service_type})
        self._counter += 1
        integration = Integration(id=f"int_{self._counter}", name=template["name"], service_type=service_type, config=config)
        self._integrations[integration.id] = integration
        return {"integration_id": integration.id, "name": integration.name, "status": "connected"}

    async def disconnect(self, integration_id: str) -> dict:
        integration = self._integrations.get(integration_id)
        if not integration:
            return {"error": "Integration not found"}
        integration.status = "disconnected"
        return {"integration_id": integration_id, "status": "disconnected"}

    async def sync(self, integration_id: str) -> dict:
        integration = self._integrations.get(integration_id)
        if not integration:
            return {"error": "Integration not found"}
        integration.last_sync = datetime.now(timezone.utc).isoformat()
        return {"integration_id": integration_id, "synced": True, "last_sync": integration.last_sync}

    def get_integration(self, integration_id: str) -> dict | None:
        integration = self._integrations.get(integration_id)
        if not integration:
            return None
        return {"id": integration.id, "name": integration.name, "type": integration.service_type, "status": integration.status, "last_sync": integration.last_sync}

    def list_integrations(self) -> list[dict]:
        return [{"id": i.id, "name": i.name, "type": i.service_type, "status": i.status} for i in self._integrations.values()]

    def get_available_integrations(self) -> list[dict]:
        return [{"type": k, "name": v["name"], "features": v["features"]} for k, v in INTEGRATION_TEMPLATES.items()]
