"""Connector SDK — Build connectors for CRM, ERP, HR, cloud storage, messaging, databases."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ConnectorDefinition:
    id: str
    name: str
    connector_type: str
    config_schema: dict
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


CONNECTOR_TEMPLATES = {
    "crm": {"name": "CRM Connector", "capabilities": ["contacts", "deals", "activities"]},
    "erp": {"name": "ERP Connector", "capabilities": ["orders", "inventory", "finance"]},
    "hr": {"name": "HR Connector", "capabilities": ["employees", "payroll", "benefits"]},
    "cloud_storage": {"name": "Cloud Storage", "capabilities": ["files", "folders", "permissions"]},
    "messaging": {"name": "Messaging Connector", "capabilities": ["channels", "messages", "threads"]},
    "database": {"name": "Database Connector", "capabilities": ["queries", "schemas", "exports"]},
    "internal_api": {"name": "Internal API", "capabilities": ["endpoints", "data", "webhooks"]},
}


class ConnectorSDK:
    def __init__(self):
        self._connectors: dict[str, ConnectorDefinition] = {}
        self._connections: list[dict] = []
        self._counter = 0

    def register_connector(self, name: str, connector_type: str, config_schema: dict | None = None) -> dict:
        self._counter += 1
        connector = ConnectorDefinition(id=f"conn_{self._counter}", name=name, connector_type=connector_type, config_schema=config_schema or {})
        self._connectors[connector.id] = connector
        return {"connector_id": connector.id, "name": name, "type": connector_type}

    async def connect(self, connector_id: str, config: dict) -> dict:
        connector = self._connectors.get(connector_id)
        if not connector:
            return {"error": "Connector not found"}
        self._connections.append({"connector_id": connector_id, "status": "connected", "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"connector_id": connector_id, "status": "connected"}

    async def sync(self, connector_id: str) -> dict:
        return {"connector_id": connector_id, "synced": True, "records": 0}

    def list_connectors(self) -> list[dict]:
        return [{"id": c.id, "name": c.name, "type": c.connector_type, "status": c.status} for c in self._connectors.values()]

    def get_templates(self) -> list[dict]:
        return [{"type": k, "name": v["name"], "capabilities": v["capabilities"]} for k, v in CONNECTOR_TEMPLATES.items()]
