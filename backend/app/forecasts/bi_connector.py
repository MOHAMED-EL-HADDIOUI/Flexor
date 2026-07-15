"""BI Connector — Power BI, Tableau, Looker, Metabase integration."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class BIConnection:
    id: str
    name: str
    platform: str  # powerbi, tableau, looker, metabase
    status: str = "connected"
    config: dict = field(default_factory=dict)


class BIConnector:
    def __init__(self):
        self._connections: dict[str, BIConnection] = {}
        self._exports: list[dict] = []
        self._counter = 0

    async def connect(self, platform: str, config: dict) -> dict:
        self._counter += 1
        connection = BIConnection(id=f"bi_{self._counter}", name=f"{platform.title()} Connection", platform=platform, config=config)
        self._connections[connection.id] = connection
        return {"connection_id": connection.id, "platform": platform, "status": "connected"}

    async def export_data(self, connection_id: str, data: dict, format: str = "json") -> dict:
        connection = self._connections.get(connection_id)
        if not connection:
            return {"error": "Connection not found"}

        self._exports.append({
            "connection_id": connection_id,
            "format": format,
            "rows": len(data) if isinstance(data, list) else 1,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"export_id": f"export_{len(self._exports)}", "format": format, "status": "completed"}

    async def sync_to_warehouse(self, connection_id: str, dataset: str) -> dict:
        connection = self._connections.get(connection_id)
        if not connection:
            return {"error": "Connection not found"}

        return {"dataset": dataset, "synced": True, "timestamp": datetime.now(timezone.utc).isoformat()}

    def list_connections(self) -> list[dict]:
        return [{"id": c.id, "name": c.name, "platform": c.platform, "status": c.status} for c in self._connections.values()]

    def get_export_history(self, limit: int = 20) -> list[dict]:
        return self._exports[-limit:]
