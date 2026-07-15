"""Feedback Collector — Collect user feedback and satisfaction."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class FeedbackEntry:
    id: str
    user_id: str
    feedback_type: str
    rating: int
    comment: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class FeedbackCollector:
    def __init__(self):
        self._entries: list[FeedbackEntry] = []
        self._counter = 0

    async def collect_feedback(self, user_id: str, feedback_type: str, rating: int, comment: str = "") -> dict:
        self._counter += 1
        entry = FeedbackEntry(id=f"fb_{self._counter}", user_id=user_id, feedback_type=feedback_type, rating=rating, comment=comment)
        self._entries.append(entry)
        return {"feedback_id": entry.id, "rating": rating, "thank_you": "Thank you for your feedback!"}

    def get_satisfaction_score(self) -> dict:
        if not self._entries:
            return {"score": 0, "responses": 0}
        avg_rating = sum(e.rating for e in self._entries) / len(self._entries)
        return {"score": round(avg_rating, 1), "responses": len(self._entries)}

    def get_feedback_by_type(self, feedback_type: str) -> list[dict]:
        entries = [e for e in self._entries if e.feedback_type == feedback_type]
        return [{"id": e.id, "rating": e.rating, "comment": e.comment, "created_at": e.created_at.isoformat()} for e in entries[-20:]]

    def get_recent_feedback(self, limit: int = 20) -> list[dict]:
        return [{"id": e.id, "type": e.feedback_type, "rating": e.rating, "comment": e.comment} for e in self._entries[-limit:]]
