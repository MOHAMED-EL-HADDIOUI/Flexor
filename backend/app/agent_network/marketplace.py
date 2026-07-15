"""Agent Marketplace — Reusable agents, plugins, capability exchange."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AgentListing:
    id: str
    name: str
    description: str
    capabilities: list[str]
    author: str
    version: str
    downloads: int = 0
    rating: float = 0.0
    listed_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AgentMarketplace:
    def __init__(self):
        self._listings: dict[str, AgentListing] = {}
        self._plugins: dict[str, dict] = {}

    def list_agent(self, agent_id: str, name: str, description: str, capabilities: list[str], author: str, version: str) -> AgentListing:
        listing = AgentListing(id=agent_id, name=name, description=description, capabilities=capabilities, author=author, version=version)
        self._listings[agent_id] = listing
        return listing

    def search_agents(self, query: str | None = None, capabilities: list[str] | None = None) -> list[dict]:
        results = list(self._listings.values())
        if query:
            query_lower = query.lower()
            results = [l for l in results if query_lower in l.name.lower() or query_lower in l.description.lower()]
        if capabilities:
            results = [l for l in results if any(c in l.capabilities for c in capabilities)]
        return [{"id": l.id, "name": l.name, "capabilities": l.capabilities, "rating": l.rating, "downloads": l.downloads} for l in results]

    def install_plugin(self, plugin_id: str, config: dict):
        self._plugins[plugin_id] = {"config": config, "installed_at": datetime.now(timezone.utc).isoformat()}

    def get_installed_plugins(self) -> list[dict]:
        return [{"id": pid, "installed_at": p["installed_at"]} for pid, p in self._plugins.items()]

    def rate_agent(self, agent_id: str, rating: float):
        if agent_id in self._listings:
            listing = self._listings[agent_id]
            listing.rating = listing.rating * 0.9 + rating * 0.1

    def get_popular(self, limit: int = 10) -> list[dict]:
        sorted_listings = sorted(self._listings.values(), key=lambda l: l.downloads, reverse=True)
        return [{"id": l.id, "name": l.name, "downloads": l.downloads, "rating": round(l.rating, 1)} for l in sorted_listings[:limit]]
