"""Plugin Framework — Discovery, installation, lifecycle, permissions, versioning."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Plugin:
    id: str
    name: str
    version: str
    author: str
    description: str
    permissions: list[str]
    config: dict = field(default_factory=dict)
    status: str = "installed"
    installed_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class PluginFramework:
    def __init__(self):
        self._plugins: dict[str, Plugin] = {}
        self._registry: list[dict] = []
        self._counter = 0

    def register_plugin(self, manifest: dict) -> dict:
        self._counter += 1
        plugin = Plugin(
            id=f"plugin_{self._counter}",
            name=manifest.get("name", "Unknown"),
            version=manifest.get("version", "1.0.0"),
            author=manifest.get("author", "Unknown"),
            description=manifest.get("description", ""),
            permissions=manifest.get("permissions", ["read"]),
        )
        self._plugins[plugin.id] = plugin
        self._registry.append({"id": plugin.id, "name": plugin.name, "version": plugin.version})
        return {"plugin_id": plugin.id, "name": plugin.name, "version": plugin.version}

    def install_plugin(self, plugin_id: str) -> dict:
        plugin = self._plugins.get(plugin_id)
        if not plugin:
            return {"error": "Plugin not found"}
        plugin.status = "installed"
        return {"plugin_id": plugin_id, "status": "installed"}

    def uninstall_plugin(self, plugin_id: str) -> dict:
        plugin = self._plugins.get(plugin_id)
        if not plugin:
            return {"error": "Plugin not found"}
        plugin.status = "uninstalled"
        return {"plugin_id": plugin_id, "status": "uninstalled"}

    def update_plugin(self, plugin_id: str, version: str) -> dict:
        plugin = self._plugins.get(plugin_id)
        if not plugin:
            return {"error": "Plugin not found"}
        plugin.version = version
        return {"plugin_id": plugin_id, "version": version}

    def check_permission(self, plugin_id: str, permission: str) -> bool:
        plugin = self._plugins.get(plugin_id)
        if not plugin:
            return False
        return permission in plugin.permissions

    def list_plugins(self) -> list[dict]:
        return [{"id": p.id, "name": p.name, "version": p.version, "author": p.author, "status": p.status} for p in self._plugins.values()]

    def get_registry(self) -> list[dict]:
        return self._registry


plugin_framework = PluginFramework()
