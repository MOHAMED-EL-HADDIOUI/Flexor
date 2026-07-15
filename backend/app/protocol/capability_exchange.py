"""Capability Exchange Protocol — Capability discovery, secure exchange, compatibility."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CapabilityOffer:
    id: str
    provider_id: str
    capability_name: str
    capability_type: str
    price: float
    quality_score: float = 0.0
    status: str = "available"


class CapabilityExchangeProtocol:
    def __init__(self):
        self._offers: dict[str, CapabilityOffer] = {}
        self._exchanges: list[dict] = []
        self._counter = 0

    def offer_capability(self, provider_id: str, capability_name: str, capability_type: str, price: float) -> CapabilityOffer:
        self._counter += 1
        offer = CapabilityOffer(id=f"offer_{self._counter}", provider_id=provider_id, capability_name=capability_name, capability_type=capability_type, price=price)
        self._offers[offer.id] = offer
        return offer

    async def discover_capabilities(self, required_type: str | None = None) -> list[dict]:
        offers = list(self._offers.values())
        if required_type:
            offers = [o for o in offers if o.capability_type == required_type and o.status == "available"]
        return [{"id": o.id, "name": o.capability_name, "type": o.capability_type, "price": o.price, "quality": o.quality_score} for o in offers]

    async def exchange_capability(self, offer_id: str, buyer_id: str) -> dict:
        offer = self._offers.get(offer_id)
        if not offer:
            return {"error": "Offer not found"}

        self._exchanges.append({
            "offer_id": offer_id,
            "buyer_id": buyer_id,
            "provider_id": offer.provider_id,
            "capability": offer.capability_name,
            "price": offer.price,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"exchange": "completed", "capability": offer.capability_name, "price": offer.price}

    def get_offers(self) -> list[dict]:
        return [{"id": o.id, "name": o.capability_name, "type": o.capability_type, "price": o.price} for o in self._offers.values()]

    def get_exchanges(self) -> list[dict]:
        return self._exchanges[-20:]

    def get_stats(self) -> dict:
        return {"total_offers": len(self._offers), "total_exchanges": len(self._exchanges)}
