"""Task Market Engine — Task discovery, capability matching, execution bidding."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class TaskListing:
    id: str
    title: str
    description: str
    required_skills: list[str]
    budget: float
    status: str = "open"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Bid:
    task_id: str
    bidder_id: str
    proposed_price: float
    estimated_time: str
    confidence: float


class TaskMarketEngine:
    def __init__(self):
        self._listings: dict[str, TaskListing] = {}
        self._bids: dict[str, list[Bid]] = {}
        self._counter = 0

    def list_task(self, title: str, description: str, required_skills: list[str], budget: float) -> TaskListing:
        self._counter += 1
        listing = TaskListing(id=f"task_{self._counter}", title=title, description=description, required_skills=required_skills, budget=budget)
        self._listings[listing.id] = listing
        return listing

    async def submit_bid(self, task_id: str, bidder_id: str, proposed_price: float, estimated_time: str, confidence: float) -> dict:
        if task_id not in self._bids:
            self._bids[task_id] = []
        bid = Bid(task_id=task_id, bidder_id=bidder_id, proposed_price=proposed_price, estimated_time=estimated_time, confidence=confidence)
        self._bids[task_id].append(bid)
        return {"bid_submitted": True, "total_bids": len(self._bids[task_id])}

    async def award_task(self, task_id: str) -> dict:
        bids = self._bids.get(task_id, [])
        if not bids:
            return {"error": "No bids found"}

        best_bid = min(bids, key=lambda b: b.proposed_price)
        listing = self._listings.get(task_id)
        if listing:
            listing.status = "awarded"

        return {"task_id": task_id, "winner": best_bid.bidder_id, "price": best_bid.proposed_price}

    def search_tasks(self, skills: list[str] | None = None) -> list[dict]:
        listings = [l for l in self._listings.values() if l.status == "open"]
        if skills:
            listings = [l for l in listings if any(s in l.required_skills for s in skills)]
        return [{"id": l.id, "title": l.title, "skills": l.required_skills, "budget": l.budget} for l in listings]

    def get_bids(self, task_id: str) -> list[dict]:
        bids = self._bids.get(task_id, [])
        return [{"bidder": b.bidder_id, "price": b.proposed_price, "time": b.estimated_time, "confidence": b.confidence} for b in bids]

    def get_stats(self) -> dict:
        return {"total_listings": len(self._listings), "open_listings": len([l for l in self._listings.values() if l.status == "open"]), "total_bids": sum(len(b) for b in self._bids.values())}
