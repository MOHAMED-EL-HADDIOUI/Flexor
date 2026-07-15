"""Plugin Registry — Discovery and registration of plugins."""
import logging
from app.plugins.base import Plugin, PluginManifest

logger = logging.getLogger(__name__)


class PluginRegistry:
    def __init__(self):
        self._plugins: dict[str, Plugin] = {}
        self._manifests: dict[str, PluginManifest] = {}

    def register(self, plugin: Plugin):
        manifest = plugin.get_manifest()
        self._plugins[manifest.name] = plugin
        self._manifests[manifest.name] = manifest
        logger.info(f"Registered plugin: {manifest.name} v{manifest.version}")

    def unregister(self, name: str):
        self._plugins.pop(name, None)
        self._manifests.pop(name, None)

    def get_plugin(self, name: str) -> Plugin | None:
        return self._plugins.get(name)

    def get_manifest(self, name: str) -> PluginManifest | None:
        return self._manifests.get(name)

    def list_plugins(self) -> list[PluginManifest]:
        return list(self._manifests.values())

    def get_plugins_for_category(self, category: str) -> list[Plugin]:
        return [
            plugin for plugin, manifest in self._plugins.items()
            if category in manifest.challenge_categories
        ]


plugin_registry = PluginRegistry()
