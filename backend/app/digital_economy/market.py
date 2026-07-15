"""Intelligence Market V3 — Autonomous services, agent businesses, intelligence exchange."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class MarketListing:
    id: str
    name: str
    listing_type: str  # service, agent_business, intelligence
    price: float
    quality_score: float = 0.0
    transactions: int = 0
    status: str = "active"
    listed_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceMarketV3:
    def __init__(self):
        self._listings: dict[str, MarketListing] = {}
        self._transactions: list[dict] = []
        self._counter = 0

    def list_item(self, name: str, listing_type: str, price: float) -> MarketListing:
        self._counter += 1
        listing = MarketListing(id=f"mkt_{self._counter}", name=name, listing_type=listing_type, price=price)
        self._listings[listing.id] = listing
        return listing

    async def purchase(self, listing_id: str, buyer_id: str) -> dict:
        listing = self._listings.get(listing_id)
        if not listing:
            return {"error": "Listing not found"}

        listing.transactions += 1
        self._transactions.append({
            "listing_id": listing_id,
            "buyer_id": buyer_id,
            "price": listing.price,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"transaction": "completed", "price": listing.price}

    def search(self, query: str | None = None, listing_type: str | None = None) -> list[dict]:
        listings = [l for l in self._listings.values() if l.status == "active"]
        if query:
            query_lower = query.lower()
            listings = [l for l in listings if query_lower in l.name.lower()]
        if listing_type:
            listings = [l for l in listings if l.listing_type == listing_type]
        return [{"id": l.id, "name": l.name, "type": l.listing_type, "price": l.price, "quality": l.quality_score, "transactions": l.transactions} for l in listings]

    def get_popular(self, limit: int = 10) -> list[dict]:
        sorted_listings = sorted(self._listings.values(), key=lambda l: l.transactions, reverse=True)
        return [{"id": l.id, "name": l.name, "transactions": l.transactions, "price": l.price} for l in sorted_listings[:limit]]

    def get_stats(self) -> dict:
        total_revenue = sum(t["price"] for t in self._transactions)
        return {"total_listings": len(self._listings), "total_transactions": len(self._transactions), "total_revenue": round(total_revenue, 2)}
