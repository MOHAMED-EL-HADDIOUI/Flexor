"""Intelligence Marketplace V2 — AI services trading, agent subscriptions, capability licensing."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ServiceListing:
    id: str
    name: str
    service_type: str
    price: float
    quality_score: float = 0.0
    usage_count: int = 0
    status: str = "active"
    listed_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceMarketplaceV2:
    def __init__(self):
        self._listings: dict[str, ServiceListing] = {}
        self._transactions: list[dict] = []
        self._counter = 0

    def list_service(self, name: str, service_type: str, price: float) -> ServiceListing:
        self._counter += 1
        listing = ServiceListing(id=f"list_{self._counter}", name=name, service_type=service_type, price=price)
        self._listings[listing.id] = listing
        return listing

    async def purchase_service(self, listing_id: str, buyer_id: str) -> dict:
        listing = self._listings.get(listing_id)
        if not listing:
            return {"error": "Listing not found"}

        listing.usage_count += 1
        self._transactions.append({
            "listing_id": listing_id,
            "buyer_id": buyer_id,
            "price": listing.price,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"transaction": "completed", "price": listing.price}

    def search_services(self, query: str | None = None, service_type: str | None = None) -> list[dict]:
        listings = [l for l in self._listings.values() if l.status == "active"]
        if query:
            query_lower = query.lower()
            listings = [l for l in listings if query_lower in l.name.lower()]
        if service_type:
            listings = [l for l in listings if l.service_type == service_type]
        return [{"id": l.id, "name": l.name, "type": l.service_type, "price": l.price, "quality": l.quality_score, "usage": l.usage_count} for l in listings]

    def get_popular(self, limit: int = 10) -> list[dict]:
        sorted_listings = sorted(self._listings.values(), key=lambda l: l.usage_count, reverse=True)
        return [{"id": l.id, "name": l.name, "usage": l.usage_count, "price": l.price} for l in sorted_listings[:limit]]

    def get_stats(self) -> dict:
        total_revenue = sum(t["price"] for t in self._transactions)
        return {"total_listings": len(self._listings), "total_transactions": len(self._transactions), "total_revenue": round(total_revenue, 2)}
